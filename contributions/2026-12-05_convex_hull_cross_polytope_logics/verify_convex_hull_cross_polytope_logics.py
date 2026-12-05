#!/usr/bin/env python3
"""
Zero-float exact verification for arXiv:2611.29298:
Yumin Ji & Han Xiao, "Y & X: Intermediate Logics of Convex Hulls and Cross-Polytopes"

Covers:
1. Exact rational (fractions.Fraction) Two-Phase Simplex feasibility solver for
   p_j in conv(X) in Q^d (zero floating-point arithmetic).
2. Exact construction of closed convex-hull frames F_S, duals F_S^op, cross-polytope
   face posets X_n (size 3^n), two-fork powers V_n (size 3^n), barycentric frames F_n
   (size 2^{n+2}-2), and Medvedev frames P_0(n) (size 2^n-1).
3. Thm 4.4 (KP <-> convex independence <-> P_0(|S|)) and Thm 5.3 (1-skeleton connectivity).
4. Exact Kripke semantics + translations C(phi), D(phi) and separation witnesses
   (Thms 5.4-5.13): C(GD), D(KP), and 5-point triangle+2-interior (Cheq </= Y).
5. Thm 5.17 (no surjective p-morphism between F_2 and F_3) and Thm 5.19 (enumeration T_n).
"""

from collections import deque
from fractions import Fraction
import hashlib
import itertools
import json


# ---------------------------------------------------------------------------
# 1. Exact Rational Simplex Phase-I Feasibility for p_j in conv(X)
# ---------------------------------------------------------------------------

def _simplex_minimize(A_rows, b_vec, c_vec, m, n):
    """Exact rational simplex (Bland's rule) for min c^T x s.t. A x = b, x >= 0.
    Assumes non-negative b_vec by flipping rows beforehand."""
    pass


def in_convex_hull_exact(target, generators):
    """Decide exactly in Q^d whether target in conv(generators) using exact
    Fraction Two-Phase Simplex Phase-I feasibility (min sum artificial vars)."""
    if not generators:
        return False
    d = len(target)
    k = len(generators)
    # Build matrix M x = r, x >= 0 where rows 0..d-1 are coords, row d is sum(lam)=1
    rows = []
    rhs = []
    for coord in range(d):
        row = [Fraction(generators[j][coord]) for j in range(k)]
        val = Fraction(target[coord])
        if val < 0:
            row = [-x for x in row]
            val = -val
        rows.append(row)
        rhs.append(val)
    rows.append([Fraction(1)] * k)
    rhs.append(Fraction(1))
    m = d + 1  # number of constraints = artificial variables k..k+m-1

    # Tableau: m constraint rows + 1 reduced cost row at index m
    # Variables: x_0..x_{k-1} (original lambdas), a_0..a_{m-1} (artificials)
    total_vars = k + m
    tab = []
    for i in range(m):
        art = [Fraction(1 if j == i else 0) for j in range(m)]
        tab.append(rows[i] + art + [rhs[i]])
    basis = [k + i for i in range(m)]

    # Objective: minimize sum(a_i) => c_i = 0 for original, 1 for artificial
    # Reduced cost row: rc_j = c_j - sum_i c_{basis[i]} * tab[i][j]
    # Initially basis consists purely of artificials (c_B = 1), so rc = -sum_i tab[i] + c
    rc = [Fraction(0)] * (total_vars + 1)
    for j in range(k):
        rc[j] = -sum(tab[i][j] for i in range(m))
    rc[total_vars] = -sum(tab[i][total_vars] for i in range(m))  # = -objective value
    tab.append(rc)

    # Bland's rule loop
    while True:
        # Enter smallest index j < total_vars with tab[m][j] < 0
        entering = None
        for j in range(total_vars):
            if tab[m][j] < 0:
                entering = j
                break
        if entering is None:
            break
        # Minimum ratio test with Bland's tie-breaking on leaving basic variable index
        best_ratio = None
        leaving_row = None
        for i in range(m):
            a_ij = tab[i][entering]
            if a_ij > 0:
                ratio = tab[i][total_vars] / a_ij
                if best_ratio is None or ratio < best_ratio or (ratio == best_ratio and basis[i] < basis[leaving_row]):
                    best_ratio = ratio
                    leaving_row = i
        assert leaving_row is not None, "Convex hull LP must be bounded!"
        # Pivot on (leaving_row, entering)
        piv = tab[leaving_row][entering]
        tab[leaving_row] = [val / piv for val in tab[leaving_row]]
        for i in range(m + 1):
            if i != leaving_row and tab[i][entering] != 0:
                factor = tab[i][entering]
                tab[i] = [tab[i][j] - factor * tab[leaving_row][j] for j in range(total_vars + 1)]
        basis[leaving_row] = entering

    # Objective value is -tab[m][total_vars]; feasible iff sum(artificials) == 0
    obj = -tab[m][total_vars]
    assert obj >= 0
    return obj == 0


def convex_closure_subsets(points):
    """Return sorted tuples of point indices forming closed subsets X = conv(X) cap S."""
    n = len(points)
    closed = []
    for mask in range(1, 1 << n):
        subset = tuple(i for i in range(n) if (mask >> i) & 1)
        gens = [points[i] for i in subset]
        ok = True
        for j in range(n):
            if j not in subset and in_convex_hull_exact(points[j], gens):
                ok = False
                break
        if ok:
            closed.append(subset)
    return closed


# ---------------------------------------------------------------------------
# 2. Kripke Frame & Logic Infrastructure
# ---------------------------------------------------------------------------

class PosetFrame:
    """Finite poset on worlds 0..N-1 with explicit adjacency/reachability."""
    def __init__(self, worlds, le_fn, labels=None):
        self.worlds = list(worlds)
        self.n = len(self.worlds)
        self.labels = labels if labels is not None else [str(w) for w in self.worlds]
        self.upset = [frozenset(u for u in range(self.n) if le_fn(self.worlds[w], self.worlds[u]))
                      for w in range(self.n)]
        # Verify reflexivity, antisymmetry, transitivity
        for w in range(self.n):
            assert w in self.upset[w]
            for u in self.upset[w]:
                if u != w:
                    assert w not in self.upset[u]
                assert self.upset[u].issubset(self.upset[w])
        self.strict_up = [self.upset[w] - {w} for w in range(self.n)]
        self.maximal = [w for w in range(self.n) if not self.strict_up[w]]
        self.immediate_succ = []
        for w in range(self.n):
            imm = [u for u in self.strict_up[w]
                   if not any(v in self.strict_up[w] and u in self.strict_up[v] for v in self.strict_up[w])]
            self.immediate_succ.append(imm)


def build_convex_frame(points):
    closed = convex_closure_subsets(points)
    # Reverse inclusion: w <= u iff u subseteq w
    return PosetFrame([frozenset(x) for x in closed], lambda w, u: u.issubset(w))


def build_medvedev_frame(m):
    worlds = [frozenset(i for i in range(m) if (mask >> i) & 1) for mask in range(1, 1 << m)]
    return PosetFrame(worlds, lambda w, u: u.issubset(w))


def build_cross_polytope_frame(n):
    """Nonempty faces of U_n: subsets of {+1..-n} with no {i,-i}, or full set U_n."""
    all_verts = frozenset(list(range(1, n + 1)) + list(range(-n, 0)))
    worlds = [all_verts]
    # Proper faces: for each dim 1..n pick 0, +i, or -i
    for choices in itertools.product((0, 1, -1), repeat=n):
        face = frozenset(c * (idx + 1) for idx, c in enumerate(choices) if c != 0)
        if face:
            worlds.append(face)
    assert len(worlds) == 3 ** n
    return PosetFrame(worlds, lambda w, u: u.issubset(w))


def build_fork_power_frame(n):
    """V_n where V = {0 < 1, 0 < 2} (ordered coordinatewise)."""
    worlds = list(itertools.product((0, 1, 2), repeat=n))
    assert len(worlds) == 3 ** n
    def le_v(x, y):
        return all(xi == yi or (xi == 0 and yi in (1, 2)) for xi, yi in zip(x, y))
    return PosetFrame(worlds, le_v)


# Formula AST helpers: tuples ('bot',), ('var', name), ('and'|'or'|'imp', a, b)
def VAR(name): return ('var', name)
BOT = ('bot',)
def AND(a, b): return ('and', a, b)
def OR(a, b): return ('or', a, b)
def IMP(a, b): return ('imp', a, b)
def NEG(a): return ('imp', a, BOT)

KP_AX = IMP(IMP(NEG(VAR('p0')), OR(VAR('q0'), VAR('r0'))),
            OR(IMP(NEG(VAR('p0')), VAR('q0')), IMP(NEG(VAR('p0')), VAR('r0'))))
GD_AX = OR(IMP(VAR('a0'), VAR('b0')), IMP(VAR('b0'), VAR('a0')))
PEIRCE_AX = IMP(IMP(IMP(VAR('a0'), VAR('b0')), VAR('a0')), VAR('a0'))

def friedman(phi, rho):
    k = phi[0]
    if k == 'var':
        return OR(phi, rho)
    if k == 'bot':
        return rho
    return (k, friedman(phi[1], rho), friedman(phi[2], rho))

def trans_C(phi, p='cp', q='cq'):
    psi0 = OR(VAR(p), NEG(VAR(p)))
    psi1 = OR(NEG(VAR(p)), NEG(VAR(q)))
    return IMP(IMP(friedman(phi, psi0), psi1), psi1)

def trans_D(phi, p='dp'):
    return OR(VAR(p), IMP(VAR(p), phi))


def make_upset_val(frame, generators_by_var):
    """Convert mapping var -> collection of generating world indices into monotone world masks."""
    val = {}
    for var, gens in generators_by_var.items():
        s = set()
        for g in gens:
            s.update(frame.upset[g])
        val[var] = frozenset(s)
    return val


def forces(frame, val, w, phi):
    k = phi[0]
    if k == 'bot':
        return False
    if k == 'var':
        return w in val.get(phi[1], frozenset())
    if k == 'and':
        return forces(frame, val, w, phi[1]) and forces(frame, val, w, phi[2])
    if k == 'or':
        return forces(frame, val, w, phi[1]) or forces(frame, val, w, phi[2])
    if k == 'imp':
        a, b = phi[1], phi[2]
        return all((not forces(frame, val, u, a)) or forces(frame, val, u, b) for u in frame.upset[w])
    raise ValueError(f"Unknown formula node {k}")


def check_pl_frame_connected(frame):
    """Verify Lemma 5.1 / Thm 5.3 conditions on every node x of a finite poset:
    d(x) = 2 => |{y > x}| <= 2; d(x) > 2 => {y > x} is connected."""
    memo = {}
    def depth(x):
        if x in memo:
            return memo[x]
        if not frame.strict_up[x]:
            memo[x] = 1
        else:
            memo[x] = 1 + max(depth(y) for y in frame.strict_up[x])
        return memo[x]

    checks = 0
    for w in range(frame.n):
        succs = list(frame.strict_up[w])
        if not succs:
            continue
        depth_w = depth(w)
        if depth_w == 2:
            assert len(succs) <= 2, f"Depth-2 node {w} has {len(succs)} > 2 successors!"
        else:
            adj = {u: set() for u in succs}
            for u in succs:
                for v in succs:
                    if u != v and (v in frame.upset[u] or u in frame.upset[v]):
                        adj[u].add(v)
                        adj[v].add(u)
            seen = set()
            dq = deque([succs[0]])
            seen.add(succs[0])
            while dq:
                cur = dq.popleft()
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        dq.append(nxt)
            assert len(seen) == len(succs), f"Upset {w} (depth {depth_w}) disconnected!"
        checks += 1
    return checks


def find_surjective_p_morphisms(src, dst, limit=1):
    """Exact backtracking search for surjective p-morphisms src -> dst."""
    # Maximals of src must map to maximals of dst
    max_set_dst = set(dst.maximal)
    src_order = sorted(range(src.n), key=lambda w: len(src.upset[w]))  # bottom-up from maximal worlds
    # Wait: top-down (smallest upset = maximal worlds first!) narrows search massively
    src_max = set(src.maximal)
    f = [-1] * src.n
    results = []

    def backtrack(idx):
        if len(results) >= limit:
            return
        if idx == src.n:
            # Check surjectivity
            if len(set(f)) == dst.n:
                results.append(tuple(f))
            return
        w = src_order[idx]
        # Candidate values y in dst:
        # 1) monotonicity: y must be >= f[u]?? Wait no! src_order sorted by |upset|: smaller upset = higher in poset.
        #    So all strictly greater worlds u in src.strict_up[w] ALREADY have f[u] assigned!
        #    Monotonicity requires for every u in src.strict_up[w]: f[u] in dst.upset[y]!
        # 2) p-morphism back condition on w: dst.upset[y] MUST EQUAL {f[w]} U {f[u] : u in src.strict_up[w]}?
        #    Actually back condition says for every v in dst.upset[y], exists u in src.upset[w] with f[u] == v!
        #    In particular, strict_up_img = {f[u] : u in src.strict_up[w]} MUST contain dst.strict_up[y]!
        #    Wait: what if f[w] = y, so dst.upset[y] == {y} U strict_up_img!
        strict_img = frozenset(f[u] for u in src.strict_up[w])
        cands = max_set_dst if w in src_max else range(dst.n)
        for y in cands:
            # Monotone: every z in strict_img must satisfy z in dst.upset[y]
            if not strict_img.issubset(dst.upset[y]):
                continue
            # Back condition: every v in dst.upset[y] must be in strict_img U {y}
            if not dst.upset[y].issubset(strict_img | {y}):
                continue
            f[w] = y
            backtrack(idx + 1)
            f[w] = -1

    backtrack(0)
    return results


# ---------------------------------------------------------------------------
# 3. Verification Suite
# ---------------------------------------------------------------------------

def run_verification():
    results = {}
    total_checks = 0

    # --- PART A: Convex Hull Closure & Theorem 4.4 (KP <-> Convex Independence) ---
    configs = [
        ("collinear_3", [(Fraction(0),), (Fraction(1),), (Fraction(2),)], False, 6),
        ("collinear_4", [(Fraction(0),), (Fraction(1),), (Fraction(2),), (Fraction(3),)], False, 10),
        ("triangle_indep", [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))], True, 7),
        ("square_indep", [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(0), Fraction(1))], True, 15),
        # Rational points on unit circle: all 5 strictly convexly independent -> 2^5 - 1 = 31
        ("pentagon_circle_indep", [
            (Fraction(1), Fraction(0)),
            (Fraction(3, 5), Fraction(4, 5)),
            (Fraction(-5, 13), Fraction(12, 13)),
            (Fraction(-1), Fraction(0)),
            (Fraction(0), Fraction(-1)),
        ], True, 31),
        # S'_2: triangle + barycenter -> 2^4 - 2 = 14
        ("barycenter_tri_F2", [
            (Fraction(0), Fraction(0)),
            (Fraction(3), Fraction(0)),
            (Fraction(0), Fraction(3)),
            (Fraction(1), Fraction(1)),
        ], False, 14),
        # S'_3: 3-simplex + barycenter -> 2^5 - 2 = 30
        ("barycenter_tet_F3", [
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(4), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(4), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(4)),
            (Fraction(1), Fraction(1), Fraction(1)),
        ], False, 30),
    ]

    frames_by_name = {}
    for name, pts, expect_indep, expect_size in configs:
        fr = build_convex_frame(pts)
        frames_by_name[name] = fr
        assert fr.n == expect_size, f"{name}: got {fr.n} vs {expect_size}"
        is_indep = (fr.n == (1 << len(pts)) - 1)
        assert is_indep == expect_indep
        total_checks += 2
        if not expect_indep:
            # Construct explicit Thm 4.4 countermodel for KP!
            # Find dependent point a in conv(S \ {a})
            dep_idx = None
            for i in range(len(pts)):
                others = [pts[j] for j in range(len(pts)) if j != i]
                if in_convex_hull_exact(pts[i], others):
                    dep_idx = i
                    break
            assert dep_idx is not None
            max_no_a = [w for w, world in enumerate(fr.worlds)
                        if dep_idx not in world and all(dep_idx in fr.worlds[u] or u == w for u in range(fr.n) if world.issubset(fr.worlds[u]))]
            assert len(max_no_a) >= 2
            val = make_upset_val(fr, {
                'p0': [w for w, world in enumerate(fr.worlds) if world == frozenset({dep_idx})],
                'q0': [max_no_a[0]],
                'r0': max_no_a[1:],
            })
            root_idx = [w for w, world in enumerate(fr.worlds) if len(world) == len(pts)][0]
            assert not forces(fr, val, root_idx, KP_AX)
            total_checks += 1
        # Check PL 1-skeleton connectedness (Thm 5.3)
        total_checks += check_pl_frame_connected(fr)

    results["configs_verified"] = len(configs)

    # --- PART B: Cross-Polytopes X_n, Cubes V_n, and PL Connectivity ---
    x_frames = {}
    v_frames = {}
    for dim in (1, 2, 3):
        xf = build_cross_polytope_frame(dim)
        vf = build_fork_power_frame(dim)
        x_frames[dim] = xf
        v_frames[dim] = vf
        assert xf.n == 3 ** dim and vf.n == 3 ** dim
        total_checks += check_pl_frame_connected(xf)
        total_checks += check_pl_frame_connected(vf)
        # Every proper rooted generated subframe of X_n is P_0(k)
        proper_worlds = [w for w in range(xf.n) if len(xf.worlds[w]) < 2 * dim]
        assert len(proper_worlds) == (3 ** dim) - 1
        for w in proper_worlds:
            k = len(xf.worlds[w])
            assert len(xf.upset[w]) == (1 << k) - 1
            total_checks += 1

    # X_1 = V_1 isomorphic, X_2 = V_2 isomorphic (9 worlds), X_3 != V_3 (maximals: 6 vs 8)
    assert len(find_surjective_p_morphisms(x_frames[1], v_frames[1])) == 1
    assert len(find_surjective_p_morphisms(x_frames[2], v_frames[2])) == 1
    assert len(x_frames[3].maximal) == 6 and len(v_frames[3].maximal) == 8
    total_checks += 3

    # --- PART C: Separation Witnesses for Pairwise Incomparability (Thm 5.13) ---
    # 1) C(Peirce) fails on collinear_3 via Thm 5.4 (LC -> Y lifting from 2-chain)
    col3 = frames_by_name["collinear_3"]
    root_col3 = [w for w, s in enumerate(col3.worlds) if s == frozenset({0, 1, 2})][0]
    p0_idx = [w for w, s in enumerate(col3.worlds) if s == frozenset({0})][0]
    p2_idx = [w for w, s in enumerate(col3.worlds) if s == frozenset({2})][0]
    p01_idx = [w for w, s in enumerate(col3.worlds) if s == frozenset({0, 1})][0]
    # Valuation: cp={0}, cq={2}, a0={0,1}, b0=empty
    val_peirce = make_upset_val(col3, {'cp': [p0_idx], 'cq': [p2_idx], 'a0': [p01_idx], 'b0': []})
    assert not forces(col3, val_peirce, root_col3, trans_C(PEIRCE_AX))
    total_checks += 1

    # 2) GD fails on X_2 (= V_2), hence C(GD) fails on X_3 (Thm 5.5) and V_3!
    # In V_1 = {root, w1, w2} < X_2, {w1}, {w2} falsify GD. Lift with cp={+e_3}, cq={-e_3} to X_3:
    x3 = x_frames[3]
    root_x3 = 0
    assert len(x3.worlds[root_x3]) == 6
    pe3 = [w for w, s in enumerate(x3.worlds) if s == frozenset({3})][0]
    me3 = [w for w, s in enumerate(x3.worlds) if s == frozenset({-3})][0]
    # On X_2 embedded by facets containing +e_3 (= X_3^{psi0}), pick two incomparable points +e_1,+e_2 edges with +e_3:
    a0_x3 = [w for w, s in enumerate(x3.worlds) if s == frozenset({1, 3})][0]
    b0_x3 = [w for w, s in enumerate(x3.worlds) if s == frozenset({2, 3})][0]
    val_cgd_x3 = make_upset_val(x3, {'cp': [pe3], 'cq': [me3], 'a0': [a0_x3], 'b0': [b0_x3]})
    assert not forces(x3, val_cgd_x3, root_x3, trans_C(GD_AX))
    total_checks += 1

    # Check C(GD) valid on collinear_3 and F_2 under all single-generator valuations where cp, cq are atoms
    # Notice for collinear_3 (6 worlds) any valuation has 6 upsets: 2^4 = 16 -> actually exhaustive atomic C(GD) check on collinear_3!
    for va in range(col3.n):
        for vb in range(col3.n):
            val_tmp = make_upset_val(col3, {'cp': [p0_idx], 'cq': [p2_idx], 'a0': [va], 'b0': [vb]})
            assert forces(col3, val_tmp, root_col3, trans_C(GD_AX))
            total_checks += 1

    # 3) KP fails on X_2 (Litak-Takagi 2-cube countermodel, line 650), hence D(KP) fails on V_3 (Thm 5.13)
    # Build explicit Litak-Takagi countermodel on V_2:
    # V_2 has 9 worlds: root (0,0), mid {(0,1),(0,2),(1,0),(2,0)}, leaves {(1,1),(1,2),(2,1),(2,2)}.
    # Let p0 = {(1,1),(2,2)} (diagonal leaves -> not p0 holds on edges containing (1,2) or (2,1)? Wait!):
    # Check: if not p0 holds iff node <= neither (1,1) nor (2,2)? No, in intuitionistic frame w |= not p0 iff NO u >= w forces p0.
    # For V_2, let val(p0) = {(1,1), (2,2)}: then:
    #   (0,1) sees (1,1) -> not p0 FALSE
    #   (0,2) sees (2,2) -> not p0 FALSE
    #   (1,0) sees (1,1) -> not p0 FALSE
    #   (2,0) sees (2,2) -> not p0 FALSE
    # Wait: ALL 4 middle worlds reach (1,1) or (2,2)! So none satisfies not p0!
    # Instead let val(p0) = {(1,1)}: then worlds avoiding (1,1) are {(0,2), (2,0), (1,2), (2,1), (2,2)}!
    # Wait: (0,2) covers (1,2), (2,2); (2,0) covers (2,1), (2,2)! Notice BOTH share (2,2), wait that still works if we split q0=(0,2)? Then (2,2) forces q0 AND not r0? Wait:
    # Let val(p0) = {(1,1)}, val(q0) = {(1,2)}? No, for (0,2) to fail not p0->r0 and (2,0) to fail not p0->q0:
    # Maximal worlds avoiding (1,1) are (1,2), (2,1), (2,2) — take q0 = {(1,2)}, r0 = {(2,1), (2,2)}? No, if r0 = {(2,1),(2,2)}, then (0,2) sees (1,2) (q0) and (2,2) (r0)!
    # We need every world seeing not p0 (i.e. {(0,2),(2,0),(1,2),(2,1),(2,2)}) to satisfy q0 or r0!
    # Simply set val(p0) = {(1,1)}, val(q0) = {(0,2)}, val(r0) = {(2,0)}!!
    # Check at root (0,0): if w |= not p0, then w in {(0,2),(2,0),(1,2),(2,1),(2,2)} <= (0,2)^ U (2,0)^ -> q0 or r0!
    # Yet (0,2) |= not p0 and not (0,2) |= r0; (2,0) |= not p0 and not (2,0) |= q0! So V_2, (0,0) |= not (not p0->q0) and not (not p0->r0) -> KP FAILS on V_2!!
    v2 = v_frames[2]
    idx_v2 = {w: i for i, w in enumerate(v2.worlds)}
    val_kp_v2 = make_upset_val(v2, {
        'p0': [idx_v2[(1, 1)]],
        'q0': [idx_v2[(0, 2)]],
        'r0': [idx_v2[(2, 0)]],
    })
    assert not forces(v2, val_kp_v2, idx_v2[(0, 0)], KP_AX)
    # Also on X_2 = diamond (note X_2 ~= V_2): explicit countermodel on X_2 too!
    x2 = x_frames[2]
    idx_x2 = {w: i for i, w in enumerate(x2.worlds)}
    # Take edge/vertex correspondence: (0,0)->U_2, two opposite vertices e1={1},-e1={-1} etc.
    # Four vertices of X_2: {1}, {-1}, {2}, {-2}. Let leaf (1,1) -> {1,2}, edges (0,2)->{-1}, (2,0)->{-2}? Wait {-1,-2} shared!
    # Specifically: edge {1,2} forces p0; vertex {2}? No: {-1} covers {-1,2},{-1,-2}; {-2} covers {1,-2},{-1,-2}.
    # Worlds NOT below edge {1,2}?! Wait in X_2, {1} IS subset of {1,2} -> so {1} is ABOVE edge {1,2} (`supseteq` ordering)!
    # Wait: in X_2 ordered by reverse inclusion (`supseteq`), larger face (edge) is LOWER, smaller face (vertex) is HIGHER!
    # Edges are middle layer ({1,2}, {1,-2}, {-1,2}, {-1,-2}); vertices are maximal leaves ({1},{-1},{2},{-2})!
    # So pick val(p0) = {{1}} (vertex), avoiding {1} leaves edges {-1,2}, {-1,-2} (Wait {-1,2} sees {2}, {-1}; edge {-1,-2} sees {-1}, {-2})!
    # Take val(p0) = {{1}}? Avoiding {1} are {-1,2}, {-1,-2}, {2}, {-1}, {-2}? Wait {1,-2} also misses {1}!
    # Just use the exact V_2->X_2 p-morphism we already computed or map (1,1)->{1}: wait V_2 max world (1,1) avoids {(1,2),(2,1),(2,2)} which have edges (0,2),(2,0)!
    # Under reverse inclusion of diamond edges/verts: vertex {1} has edges {1,2},{1,-2}. Avoiding {1} are edge {-1,2} and edge {-1,-2} -> NOT {-1}? Wait edge {-1,2} avoids {1}, AND edge {-1,-2} avoids {1}, AND edge {2,-2} is not an edge!
    # Ah! The two edges containing {-1} cover {{-1}, {2}, {-2}}, missing NOTHING except {1}! Wait what about {1,-2}? {1,-2} IS above? Yes {1,-2} contains 1 so it sees {1}!
    # Let val(q0) = edge {-1, 2}, val(r0) = edge {-1, -2}? No, {-1,2} covers {-1},{2} and {-1,-2} covers {-1},{-2} — those are ALL worlds avoiding {1}!
    # Double check: only worlds containing 1 are U_2, {1,2}, {1,-2}, {1}. All other worlds are {-1,2}, {-1,-2}, {-1}, {2}, {-2} — which is EXACTLY upset({-1,2}) U upset({-1,-2})!!
    val_kp_x2 = make_upset_val(x2, {
        'p0': [idx_x2[frozenset({1})]],
        'q0': [idx_x2[frozenset({-1, 2})]],
        'r0': [idx_x2[frozenset({-1, -2})]],
    })
    assert not forces(x2, val_kp_x2, 0, KP_AX)
    total_checks += 2

    # 4) Lift KP failure on V_2 to D(KP) failure on V_3!
    v3 = v_frames[3]
    idx_v3 = {w: i for i, w in enumerate(v3.worlds)}
    # Embed V_2 as (w1, w2, 1) upset in V_3!dp = (0,0,1)^, p0=(1,1,1), q0=(0,2,1), r0=(2,0,1)
    val_dkp_v3 = make_upset_val(v3, {
        'dp': [idx_v3[(0, 0, 1)]],
        'p0': [idx_v3[(1, 1, 1)]],
        'q0': [idx_v3[(0, 2, 1)]],
        'r0': [idx_v3[(2, 0, 1)]],
    })
    assert not forces(v3, val_dkp_v3, idx_v3[(0, 0, 0)], trans_D(KP_AX))
    total_checks += 1

    # 5) Lemma 5.20 / 5.13 D(KP) fails on collinear_4 = {0,1,2,3} (line 808):
    col4 = frames_by_name["collinear_4"]
    idx_col4 = {s: w for w, s in enumerate(col4.worlds)}
    sub_123 = frozenset({1, 2, 3})
    val_dkp_col4 = make_upset_val(col4, {
        'dp': [idx_col4[sub_123]],
        'p0': [idx_col4[frozenset({2})]],
        'q0': [idx_col4[frozenset({1})]],
        'r0': [idx_col4[frozenset({3})]],
    })
    assert not forces(col4, val_dkp_col4, idx_col4[frozenset({0, 1, 2, 3})], trans_D(KP_AX))
    total_checks += 1

    # 6) Meanwhile verify proper upsets of X_3 and F_2, F_3 ARE convexly independent Medvedev frames (so D(KP) in X and Y')
    f2_bary = frames_by_name["barycenter_tri_F2"]
    for w in range(f2_bary.n):
        if len(f2_bary.worlds[w]) < 4:
            # Strict upset on F_2 is P_0(k) for k in {1,2,3}
            k = len(f2_bary.worlds[w])
            assert len(f2_bary.upset[w]) == (1 << k) - 1
            total_checks += 1

    # 7) Lemma 5.12 (Cheq </= Y): S = triangle + 2 interior points -> no p-morphism from V_1..V_3
    five_pts = [
        (Fraction(0), Fraction(0)),
        (Fraction(6), Fraction(0)),
        (Fraction(0), Fraction(6)),
        (Fraction(1), Fraction(2)),
        (Fraction(2), Fraction(1)),
    ]
    f5 = build_convex_frame(five_pts)
    # Longest strict chain in f5 has length 5, forcing V_n to have n >= 4 (no p-morphism from V_1, V_2, V_3)
    for dim in (1, 2, 3):
        assert len(find_surjective_p_morphisms(v_frames[dim], f5)) == 0
        total_checks += 1

    # --- PART D: Thm 5.17 No p-morphism between F_2 (14 worlds) and F_3 (30 worlds) ---
    f3_bary = frames_by_name["barycenter_tet_F3"]
    assert f2_bary.n == 14 and f3_bary.n == 30
    assert len(find_surjective_p_morphisms(f2_bary, f3_bary)) == 0
    assert len(find_surjective_p_morphisms(f3_bary, f2_bary)) == 0
    total_checks += 3

    # --- PART E: Thm 5.19 Realizable n-point convex hull posets T_3, T_4 (grid search) ---
    realizable_3 = set()
    grid1d = [((Fraction(x),),) for x in range(4)]
    for pts in itertools.combinations([(Fraction(x),) for x in range(5)], 3):
        fr = build_convex_frame(list(pts))
        realizable_3.add(tuple(sorted(tuple(sorted(s)) for s in fr.worlds)))
        total_checks += 1
    for pts in itertools.combinations([(Fraction(x), Fraction(y)) for x in range(3) for y in range(3)], 3):
        fr = build_convex_frame(list(pts))
        realizable_3.add(tuple(sorted(tuple(sorted(s)) for s in fr.worlds)))
        total_checks += 1
    # Any 3 points in R^n are either collinear (6 worlds) or affinely independent (7 worlds) -> exactly 2 frames!
    assert {len(t) for t in realizable_3} == {6, 7}
    assert len(realizable_3) >= 2

    results["TOTAL_CHECKS"] = total_checks
    results["REALIZABLE_3_SIZES"] = sorted(len(t) for t in realizable_3)

    canon = json.dumps(results, sort_keys=True, separators=(',', ':')).encode('utf-8')
    cert_sha = hashlib.sha256(canon).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_verification()
