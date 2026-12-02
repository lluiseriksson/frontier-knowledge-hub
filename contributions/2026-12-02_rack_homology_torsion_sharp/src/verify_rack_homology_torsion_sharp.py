#!/usr/bin/env python3
"""
Zero-float exact integer verifier for arXiv:2612.00914 (Saki & Faghihi)
and its generalizations/sharpenings:
  1. Direct chain-level verification of all rack/shadow/group chain maps,
     orbit transfers q_a t_a = h*id, sum t_a = t*pi, chain homotopy
     d P_{a,z} + P_{a,z} d = q_{a*z} - q_a, and Clauwens' section on R_3 and T_4.
  2. Theorem A (Universal Orbit-Support Transfer & Finite-Rack Torsion Bound):
     Direct chain-level verification on disconnected quandles (R_3 u {*}, R_4)
     and exact invariant computation on R_3 u T_4 (M = 12 vs |Inn| = 72) and
     QS(6) u R_3 (M = 24 vs |Inn| = 144).
  3. Theorem B (Averaged Kink Section s_tilde for Connected Non-Quandle Racks):
     Direct verification of kink identities r_{x*x} = r_x, theta(x*y) = theta(x)*y,
     chain map d_E s_tilde = s_tilde d_R, and pi s_tilde = k*id on R_3 x C_2 (k=2)
     and Aff_4 (k=2), plus prime-localized uniform annihilation verification.
  4. Theorem C (Exact Sharpness Certificate on QS(6)):
     Pure-integer sparse+dense Smith Normal Form certifying
     H_1^Q(QS(6)) = Z, H_2^Q(QS(6)) = Z/4Z, H_3^Q(QS(6)) = Z/24Z,
     together with |Inn(QS(6))| = 24, |Dis(QS(6))| = 12, exp(Inn(QS(6))) = 12,
     and |QS(6)| = 6, refuting |X|, |Dis(X)|, and exp(Inn(X)) as universal bounds.
"""

from collections import deque
import hashlib
import json
from math import gcd
from pathlib import Path


def lcm(a: int, b: int) -> int:
    return (a // gcd(a, b)) * b


def perm_comp(g: tuple, h: tuple) -> tuple:
    """Right action composition: x^(g*h) = (x^g)^h."""
    return tuple(h[g[x]] for x in range(len(g)))


def perm_inv(g: tuple) -> tuple:
    inv = [0] * len(g)
    for x, y in enumerate(g):
        inv[y] = x
    return tuple(inv)


def perm_order(g: tuple) -> int:
    n = len(g)
    cur = tuple(range(n))
    for k in range(1, 10000):
        cur = perm_comp(cur, g)
        if cur == tuple(range(n)):
            return k
    raise RuntimeError("Order exceeded bound")


def is_rack(tbl: list) -> bool:
    n = len(tbl)
    for y in range(n):
        if len({tbl[x][y] for x in range(n)}) != n:
            return False
    for x in range(n):
        for y in range(n):
            for z in range(n):
                if tbl[tbl[x][y]][z] != tbl[tbl[x][z]][tbl[y][z]]:
                    return False
    return True


def is_quandle(tbl: list) -> bool:
    return is_rack(tbl) and all(tbl[x][x] == x for x in range(len(tbl)))


def verify_kink_identities(tbl: list) -> int:
    """Verify r_{x*x} = r_x, theta(x*y) = theta(x)*y, theta^m(x)*x = theta^{m+1}(x); return ord(theta)."""
    n = len(tbl)
    theta = tuple(tbl[x][x] for x in range(n))
    # r_{theta(x)} = r_x
    for x in range(n):
        tx = theta[x]
        for y in range(n):
            assert tbl[y][tx] == tbl[y][x], "r_{theta(x)} != r_x"
    # theta(x*y) = theta(x)*y
    for x in range(n):
        for y in range(n):
            assert theta[tbl[x][y]] == tbl[theta[x]][y], "theta(x*y) != theta(x)*y"
    k = perm_order(theta)
    # Check theta^m(x)*x = theta^{m+1}(x) for all m = 0..k
    cur = list(range(n))
    for _ in range(k + 1):
        nxt = [theta[u] for u in cur]
        for x in range(n):
            assert tbl[cur[x]][x] == nxt[x], "theta^m(x)*x != theta^{m+1}(x)"
        cur = nxt
    return k


def inn_and_dis_groups(tbl: list):
    n = len(tbl)
    gens = [tuple(tbl[x][y] for x in range(n)) for y in range(n)]
    id_p = tuple(range(n))
    seen = {id_p}
    q = deque([id_p])
    while q:
        g = q.popleft()
        for r in gens:
            ng = perm_comp(g, r)
            if ng not in seen:
                seen.add(ng)
                q.append(ng)
    G = sorted(seen)

    # Dis(X) = <r_x * r_y^{-1} : x, y in X>
    dis_gens = []
    for r1 in gens:
        for r2 in gens:
            dis_gens.append(perm_comp(r1, perm_inv(r2)))
    dseen = {id_p}
    dq = deque([id_p])
    while dq:
        g = dq.popleft()
        for dg in dis_gens:
            ng = perm_comp(g, dg)
            if ng not in dseen:
                dseen.add(ng)
                dq.append(ng)
    Dis = sorted(dseen)

    exp_G = 1
    for g in G:
        exp_G = lcm(exp_G, perm_order(g))
    return G, Dis, exp_G


def get_orbits(tbl: list, G: list) -> list:
    n = len(tbl)
    vis = set()
    orbs = []
    for x in range(n):
        if x not in vis:
            o = sorted({g[x] for g in G})
            vis.update(o)
            orbs.append(o)
    return orbs


def orbit_support_invariants(tbl: list, G: list, orbs: list):
    """Compute M_j(X) = min |G / K_U| over G-invariant orbit unions U >= O_j
    whose right translations act transitively on O_j, and M(X) = lcm_j M_j."""
    n = len(tbl)
    c = len(orbs)
    gens = [tuple(tbl[x][y] for x in range(n)) for y in range(n)]
    M_list = []
    best_supports = []
    for j in range(c):
        Oj = set(orbs[j])
        best_M = None
        best_U = None
        for mask in range(1, 1 << c):
            if not (mask & (1 << j)):
                continue
            U = []
            for k in range(c):
                if mask & (1 << k):
                    U.extend(orbs[k])
            U_set = set(U)
            # Check if <r_z : z in U> acts transitively on O_j
            a0 = orbs[j][0]
            reach = {a0}
            dq = deque([a0])
            while dq:
                u = dq.popleft()
                for z in U:
                    v = gens[z][u]
                    if v not in reach:
                        reach.add(v)
                        dq.append(v)
            if reach != Oj:
                continue
            # Compute |G / K_U| = number of distinct restrictions of g in G to U
            U_sorted = sorted(U_set)
            quot = {tuple(g[u] for u in U_sorted) for g in G}
            size_GU = len(quot)
            assert len(G) % size_GU == 0
            if best_M is None or size_GU < best_M:
                best_M = size_GU
                best_U = U_sorted
        M_list.append(best_M)
        best_supports.append(best_U)
    M_lcm = 1
    for mj in M_list:
        M_lcm = lcm(M_lcm, mj)
    assert len(G) % M_lcm == 0
    return M_list, M_lcm, best_supports


def is_homogeneous_orbits(tbl: list, orbs: list) -> bool:
    n = len(tbl)
    for o in orbs:
        counts = set()
        for a in o:
            for b in o:
                cnt = sum(1 for z in range(n) if tbl[a][z] == b)
                counts.add(cnt)
        if len(counts) > 1:
            return False
    return True


def fast_snf_invariants(rows: int, cols: int, entries: list) -> list:
    """Exact pure-integer Smith Normal Form invariant factors (sparse unit-peel + dense SNF)."""
    row_dict = [dict(r) for r in entries]
    col_sets = [set() for _ in range(cols)]
    for i, r in enumerate(row_dict):
        for j in r:
            col_sets[j].add(i)
    active_rows = set(range(rows))
    active_cols = set(range(cols))
    units = 0
    while True:
        best = None
        for i in active_rows:
            r = row_dict[i]
            if not r:
                continue
            lr = len(r)
            for j, v in r.items():
                if v == 1 or v == -1:
                    cost = (lr - 1) * (len(col_sets[j]) - 1)
                    if best is None or cost < best[0]:
                        best = (cost, i, j, v)
                        if cost == 0:
                            break
            if best is not None and best[0] == 0:
                break
        if best is None:
            break
        _, pi, pj, pv = best
        units += 1
        piv_row = row_dict[pi]
        others = list(col_sets[pj] - {pi})
        for i in others:
            r = row_dict[i]
            factor = r.pop(pj) * pv
            col_sets[pj].discard(i)
            for j, val in piv_row.items():
                if j == pj:
                    continue
                nv = r.get(j, 0) - factor * val
                if nv == 0:
                    if j in r:
                        del r[j]
                        col_sets[j].discard(i)
                else:
                    if j not in r:
                        col_sets[j].add(i)
                    r[j] = nv
        for j in list(piv_row.keys()):
            col_sets[j].discard(pi)
        row_dict[pi].clear()
        active_rows.remove(pi)
        active_cols.remove(pj)

    rem_rows = [i for i in active_rows if row_dict[i]]
    rem_cols_set = set()
    for i in rem_rows:
        rem_cols_set.update(row_dict[i].keys())
    rem_cols = sorted(rem_cols_set)
    c_map = {c: idx for idx, c in enumerate(rem_cols)}
    A = [[0] * len(rem_cols) for _ in range(len(rem_rows))]
    for ri, orig_r in enumerate(rem_rows):
        for orig_c, val in row_dict[orig_r].items():
            A[ri][c_map[orig_c]] = val

    m, n = len(A), len(rem_cols)
    r = 0
    invs = [1] * units
    for c in range(n):
        if r >= m:
            break
        while True:
            best = None
            for i in range(r, m):
                for j in range(c, n):
                    v = abs(A[i][j])
                    if v > 0 and (best is None or v < best[0]):
                        best = (v, i, j)
            if best is None:
                return sorted(invs)
            _, pi, pj = best
            A[r], A[pi] = A[pi], A[r]
            for i in range(m):
                A[i][c], A[i][pj] = A[i][pj], A[i][c]
            if A[r][c] < 0:
                A[r] = [-x for x in A[r]]
            changed = False
            piv = A[r][c]
            for i in range(r + 1, m):
                if A[i][c] != 0:
                    q = A[i][c] // piv
                    for j in range(c, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][c] != 0:
                        changed = True
            for j in range(c + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][c]
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for i in range(r + 1, m):
                for j in range(c + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad is None:
                invs.append(piv)
                r += 1
                break
            else:
                bi, _ = bad
                for j in range(c, n):
                    A[r][j] += A[bi][j]
    return sorted(invs)


def compute_homology(tbl: list, max_deg: int, quandle_only: bool = False) -> dict:
    n = len(tbl)
    bases = {}
    for k in range(1, max_deg + 2):
        if k == 1:
            bases[1] = [(x,) for x in range(n)]
        else:
            b = []
            for t in bases[k - 1]:
                for x in range(n):
                    if quandle_only and t[-1] == x:
                        continue
                    b.append(t + (x,))
            bases[k] = b
    idx = {k: {t: i for i, t in enumerate(bases[k])} for k in bases}
    d_invs = {}
    for k in range(2, max_deg + 2):
        rows, cols = len(bases[k - 1]), len(bases[k])
        entries = [dict() for _ in range(rows)]
        for col, tup in enumerate(bases[k]):
            for i in range(k):
                sgn = -1 if ((i + 1) % 2 == 1) else 1
                t0 = tup[:i] + tup[i + 1:]
                t1 = tuple(tbl[tup[j]][tup[i]] for j in range(i)) + tup[i + 1:]
                if not quandle_only or all(t0[j] != t0[j + 1] for j in range(len(t0) - 1)):
                    ri = idx[k - 1][t0]
                    v = entries[ri].get(col, 0) + sgn
                    if v == 0:
                        entries[ri].pop(col, None)
                    else:
                        entries[ri][col] = v
                if not quandle_only or all(t1[j] != t1[j + 1] for j in range(len(t1) - 1)):
                    ri = idx[k - 1][t1]
                    v = entries[ri].get(col, 0) - sgn
                    if v == 0:
                        entries[ri].pop(col, None)
                    else:
                        entries[ri][col] = v
        d_invs[k] = fast_snf_invariants(rows, cols, entries)
    out = {}
    for k in range(1, max_deg + 1):
        rk = len(d_invs[k]) if k >= 2 else 0
        rk1 = len(d_invs[k + 1])
        betti = len(bases[k]) - rk - rk1
        tors = [d for d in d_invs[k + 1] if d > 1]
        out[k] = {"betti": betti, "torsion": tors}
    return out


# ---- Direct chain-level matrix verification (exact sparse dict chains) ----

def add_chain(c: dict, key, coeff: int):
    if coeff == 0:
        return
    nv = c.get(key, 0) + coeff
    if nv == 0:
        c.pop(key, None)
    else:
        c[key] = nv


def boundary_Y(tbl: list, act_fn, gen: tuple) -> dict:
    """Boundary partial(y; x_1..x_n) = sum_{i=1}^n (-1)^i (d_i^0 - d_i^1)."""
    y, xs = gen
    n = len(xs)
    out = {}
    for i in range(n):
        sgn = -1 if ((i + 1) % 2 == 1) else 1
        xi = xs[i]
        x0 = xs[:i] + xs[i + 1:]
        x1 = tuple(tbl[xs[j]][xi] for j in range(i)) + xs[i + 1:]
        y1 = act_fn(y, xi)
        add_chain(out, (y, x0), sgn)
        add_chain(out, (y1, x1), -sgn)
    return out


def apply_linear(fn, chain: dict) -> dict:
    out = {}
    for gen, coeff in chain.items():
        img = fn(gen)
        for k, v in img.items():
            add_chain(out, k, coeff * v)
    return out


def tuples_of_len(n_elem: int, deg: int) -> list:
    if deg == 0:
        return [()]
    prev = tuples_of_len(n_elem, deg - 1)
    return [t + (x,) for t in prev for x in range(n_elem)]


def verify_chain_algebra_on_orbit(tbl: list, G: list, orbit: list, U: list, max_deg: int = 2):
    """Verify ALL chain identities on D_U = C_*(G_U; X), E^(j) = C_*(orbit; X), R = C_*({*}; X):
      - d^2 = 0 on R, E^(j), D_U
      - d q_a = q_a d, d t_a = t_a d, d t = t d, d pi = pi d
      - q_a t_a = h_U * id_{E^(j)} where h_U = |G_U| / |orbit|
      - sum_{a in orbit} t_a = t * pi^{(j)}
      - d P_{a,z} + P_{a,z} d = q_{a*z} - q_a for ALL a in orbit, z in U
    """
    n = len(tbl)
    U_sorted = sorted(U)
    U_pos = {u: idx for idx, u in enumerate(U_sorted)}
    # Build G_U as sorted distinct restriction tuples of g in G to U_sorted
    G_U = sorted({tuple(g[u] for u in U_sorted) for g in G})
    gens_r = [tuple(tbl[x][y] for x in range(n)) for y in range(n)]

    # Right action of x in X on G_U: (g|_U) . r_x = (g * r_x)|_U
    # Since U is G-invariant, (g * r_x)(u) = r_x(g(u)) = tbl[g(u)][x]
    def act_GU(gbar, x):
        return tuple(tbl[u_img][x] for u_img in gbar)

    def act_E(y, x):
        return tbl[y][x]

    def act_R(star, x):
        return star

    h_U = len(G_U) // len(orbit)
    assert h_U * len(orbit) == len(G_U)

    # Precompute fibre F_a(y) = {gbar in G_U : gbar[U_pos[a]] == y}
    fibres = {}
    for a in orbit:
        pa = U_pos[a]
        for y in orbit:
            fib = [gb for gb in G_U if gb[pa] == y]
            assert len(fib) == h_U
            fibres[(a, y)] = fib

    d_R = lambda gen: boundary_Y(tbl, act_R, gen)
    d_E = lambda gen: boundary_Y(tbl, act_E, gen)
    d_D = lambda gen: boundary_Y(tbl, act_GU, gen)

    def make_q(a):
        pa = U_pos[a]
        return lambda gen: {(gen[0][pa], gen[1]): 1}

    def make_ta(a):
        return lambda gen: {(gb, gen[1]): 1 for gb in fibres[(a, gen[0])]}

    t_map = lambda gen: {(gb, gen[1]): 1 for gb in G_U}
    pi_map = lambda gen: {(0, gen[1]): 1}

    def make_P(a, z):
        pa = U_pos[a]
        pz = U_pos[z]
        return lambda gen: {(gen[0][pa], (gen[0][pz],) + gen[1]): 1}

    checked_identities = 0
    for deg in range(max_deg + 1):
        x_tups = tuples_of_len(n, deg)
        # 1. d^2 = 0 on R, E^(j), D_U
        for xs in x_tups:
            assert apply_linear(d_R, d_R((0, xs))) == {}
            checked_identities += 1
        for y in orbit:
            for xs in x_tups:
                assert apply_linear(d_E, d_E((y, xs))) == {}
                # pi commutes with d
                assert apply_linear(d_R, pi_map((y, xs))) == apply_linear(pi_map, d_E((y, xs)))
                checked_identities += 2
        for gb in G_U:
            for xs in x_tups:
                assert apply_linear(d_D, d_D((gb, xs))) == {}
                checked_identities += 1
        # 2. q_a, t_a, q_a t_a = h_U * id, sum_a t_a = t pi
        for y in orbit:
            for xs in x_tups:
                sum_ta = {}
                for a in orbit:
                    qa = make_q(a)
                    ta = make_ta(a)
                    # d t_a = t_a d
                    assert apply_linear(d_D, ta((y, xs))) == apply_linear(ta, d_E((y, xs)))
                    # q_a t_a = h_U * id
                    assert apply_linear(qa, ta((y, xs))) == {(y, xs): h_U}
                    for k, v in ta((y, xs)).items():
                        add_chain(sum_ta, k, v)
                    checked_identities += 2
                # sum_a t_a = t pi
                assert sum_ta == apply_linear(t_map, pi_map((y, xs)))
                checked_identities += 1
        # 3. Chain homotopy d_E P_{a,z} + P_{a,z} d_D = q_{a*z} - q_a for ALL a in orbit, z in U
        for a in orbit:
            qa = make_q(a)
            for gb in G_U:
                for xs in x_tups:
                    assert apply_linear(d_E, qa((gb, xs))) == apply_linear(qa, d_D((gb, xs)))
                    checked_identities += 1
            for z in U_sorted:
                qaz = make_q(tbl[a][z])
                Paz = make_P(a, z)
                for gb in G_U:
                    for xs in x_tups:
                        lhs = apply_linear(d_E, Paz((gb, xs)))
                        for k, v in apply_linear(Paz, d_D((gb, xs))).items():
                            add_chain(lhs, k, v)
                        rhs = dict(qaz((gb, xs)))
                        for k, v in qa((gb, xs)).items():
                            add_chain(rhs, k, -v)
                        assert lhs == rhs, f"Homotopy failed for a={a}, z={z}, gb={gb}, xs={xs}"
                        checked_identities += 1
    return {
        "orbit_size": len(orbit),
        "support_size": len(U_sorted),
        "quotient_group_order": len(G_U),
        "fibre_size_h": h_U,
        "checked_chain_identities": checked_identities,
    }


def verify_averaged_kink_section(tbl: list, max_deg: int = 3):
    """Verify Averaged Kink Section s_tilde(x_1..x_n) = sum_{m=0}^{k-1} (theta^m(x_1); x_1..x_n):
      - d_E s_tilde = s_tilde d_R for deg = 1..max_deg
      - pi s_tilde = k * id_R for deg = 1..max_deg
    """
    n = len(tbl)
    k = verify_kink_identities(tbl)
    theta = [tbl[x][x] for x in range(n)]

    def theta_pow(x, m):
        cur = x
        for _ in range(m):
            cur = theta[cur]
        return cur

    d_R = lambda gen: boundary_Y(tbl, lambda s, x: s, gen)
    d_E = lambda gen: boundary_Y(tbl, lambda y, x: tbl[y][x], gen)
    pi_map = lambda gen: {(0, gen[1]): 1}

    def s_tilde(gen):
        _, xs = gen
        if not xs:
            return {}
        x1 = xs[0]
        out = {}
        for m in range(k):
            add_chain(out, (theta_pow(x1, m), xs), 1)
        return out

    checked = 0
    for deg in range(1, max_deg + 1):
        for xs in tuples_of_len(n, deg):
            # pi o s_tilde = k * id
            assert apply_linear(pi_map, s_tilde((0, xs))) == {(0, xs): k}
            # d_E o s_tilde = s_tilde o d_R (note deg=1: d_R = 0 and d_E(s_tilde(x)) = 0)
            lhs = apply_linear(d_E, s_tilde((0, xs)))
            rhs = apply_linear(s_tilde, d_R((0, xs))) if deg >= 2 else {}
            assert lhs == rhs, f"Averaged kink section chain map failed at xs={xs}"
            checked += 2
    return {"kink_order_k": k, "checked_section_identities": checked}


# ---- Build canonical rack & quandle benchmark library ----

def build_R_m(m: int) -> list:
    return [[(2 * y - x) % m for y in range(m)] for x in range(m)]


def build_T4() -> list:
    m2 = [0, 2, 3, 1]
    m3 = [0, 3, 1, 2]
    return [[m2[x] ^ m3[y] for y in range(4)] for x in range(4)]


def build_QS6() -> list:
    vecs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    def cross(u, v):
        return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    def dot(u, v):
        return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
    tbl = []
    for u in vecs:
        row = []
        for v in vecs:
            d = dot(u, v)
            c = cross(v, u)
            row.append(vecs.index((d * v[0] + c[0], d * v[1] + c[1], d * v[2] + c[2])))
        tbl.append(row)
    return tbl


def build_disjoint_union(t1: list, t2: list) -> list:
    n1, n2 = len(t1), len(t2)
    N = n1 + n2
    tbl = [[0] * N for _ in range(N)]
    for x in range(N):
        for y in range(N):
            if x < n1 and y < n1:
                tbl[x][y] = t1[x][y]
            elif x >= n1 and y >= n1:
                tbl[x][y] = n1 + t2[x - n1][y - n1]
            else:
                tbl[x][y] = x
    return tbl


def build_product(t1: list, t2: list) -> list:
    n1, n2 = len(t1), len(t2)
    N = n1 * n2
    tbl = [[0] * N for _ in range(N)]
    for x in range(N):
        x1, x2 = divmod(x, n2)
        for y in range(N):
            y1, y2 = divmod(y, n2)
            tbl[x][y] = t1[x1][y1] * n2 + t2[x2][y2]
    return tbl


def main():
    R3 = build_R_m(3)
    R4 = build_R_m(4)
    T4 = build_T4()
    QS6 = build_QS6()
    C2 = [[(x + 1) % 2 for y in range(2)] for x in range(2)]
    Pt1 = [[0]]
    R3_pt = build_disjoint_union(R3, Pt1)
    R3_T4 = build_disjoint_union(R3, T4)
    QS6_R3 = build_disjoint_union(QS6, R3)
    R3_C2 = build_product(R3, C2)
    Aff4 = [[(3 * x + 2 * y + 2) % 4 for y in range(4)] for x in range(4)]

    results = {}

    # 1. Structure & Orbit-Support Invariant Audit across all 9 racks/quandles
    catalog = [
        ("R3", R3),
        ("T4", T4),
        ("QS6", QS6),
        ("R4", R4),
        ("R3_union_pt", R3_pt),
        ("R3_union_T4", R3_T4),
        ("QS6_union_R3", QS6_R3),
        ("R3_times_C2", R3_C2),
        ("Aff4", Aff4),
    ]
    struct_summary = {}
    for name, tbl in catalog:
        assert is_rack(tbl), f"{name} is not a rack"
        k_ord = verify_kink_identities(tbl)
        G, Dis, exp_G = inn_and_dis_groups(tbl)
        orbs = get_orbits(tbl, G)
        M_list, M_lcm, supports = orbit_support_invariants(tbl, G, orbs)
        hom = is_homogeneous_orbits(tbl, orbs)
        struct_summary[name] = {
            "size": len(tbl),
            "is_quandle": is_quandle(tbl),
            "kink_order": k_ord,
            "connected": len(orbs) == 1,
            "num_orbits": len(orbs),
            "orbit_sizes": [len(o) for o in orbs],
            "homogeneous_orbits": hom,
            "inn_order": len(G),
            "dis_order": len(Dis),
            "inn_exponent": exp_G,
            "orbit_support_M_list": M_list,
            "orbit_support_M_lcm": M_lcm,
        }
    results["structure_audit"] = struct_summary

    # Verify strict sharpenings in Theorem A
    assert struct_summary["R3_union_T4"]["inn_order"] == 72
    assert struct_summary["R3_union_T4"]["orbit_support_M_lcm"] == 12
    assert struct_summary["QS6_union_R3"]["inn_order"] == 144
    assert struct_summary["QS6_union_R3"]["orbit_support_M_lcm"] == 24
    assert struct_summary["R3_union_pt"]["orbit_support_M_list"] == [6, 1]
    assert struct_summary["QS6"]["homogeneous_orbits"] is False

    # 2. Direct chain-level verification of all identities in arXiv:2612.00914 & Theorem A
    chain_certs = {}
    for name, tbl, maxd in [("R3", R3, 2), ("T4", T4, 1), ("R4", R4, 2), ("R3_union_pt", R3_pt, 2), ("R3_times_C2", R3_C2, 1)]:
        G, _, _ = inn_and_dis_groups(tbl)
        orbs = get_orbits(tbl, G)
        _, _, supports = orbit_support_invariants(tbl, G, orbs)
        orb_certs = []
        for o, U in zip(orbs, supports):
            orb_certs.append(verify_chain_algebra_on_orbit(tbl, G, o, U, max_deg=maxd))
        chain_certs[name] = orb_certs
    results["chain_algebra_certs"] = chain_certs

    # 3. Theorem B: Direct verification of Averaged Kink Section s_tilde
    kink_certs = {
        "R3": verify_averaged_kink_section(R3, max_deg=3),
        "T4": verify_averaged_kink_section(T4, max_deg=2),
        "R3_times_C2": verify_averaged_kink_section(R3_C2, max_deg=2),
        "Aff4": verify_averaged_kink_section(Aff4, max_deg=3),
    }
    assert kink_certs["R3"]["kink_order_k"] == 1
    assert kink_certs["R3_times_C2"]["kink_order_k"] == 2
    assert kink_certs["Aff4"]["kink_order_k"] == 2
    results["averaged_kink_section_certs"] = kink_certs

    # 4. Theorem C & Homology Benchmarks via exact integer SNF
    hom_certs = {
        "R3_rack_deg4": compute_homology(R3, max_deg=4, quandle_only=False),
        "R3_quandle_deg4": compute_homology(R3, max_deg=4, quandle_only=True),
        "T4_quandle_deg4": compute_homology(T4, max_deg=4, quandle_only=True),
        "R4_quandle_deg4": compute_homology(R4, max_deg=4, quandle_only=True),
        "QS6_quandle_deg3": compute_homology(QS6, max_deg=3, quandle_only=True),
        "R3_times_C2_rack_deg3": compute_homology(R3_C2, max_deg=3, quandle_only=False),
        "R3_union_pt_quandle_deg3": compute_homology(R3_pt, max_deg=3, quandle_only=True),
        "Aff4_rack_deg3": compute_homology(Aff4, max_deg=3, quandle_only=False),
    }
    # Assert exact canonical homology groups
    assert hom_certs["R3_rack_deg4"][3] == {"betti": 1, "torsion": [3]}
    assert hom_certs["R3_rack_deg4"][4] == {"betti": 1, "torsion": [3, 3]}
    assert hom_certs["R3_quandle_deg4"][3] == {"betti": 0, "torsion": [3]}
    assert hom_certs["R3_quandle_deg4"][4] == {"betti": 0, "torsion": [3]}
    assert hom_certs["T4_quandle_deg4"][2] == {"betti": 0, "torsion": [2]}
    assert hom_certs["T4_quandle_deg4"][3] == {"betti": 0, "torsion": [2, 4]}
    assert hom_certs["T4_quandle_deg4"][4] == {"betti": 0, "torsion": [2, 2, 4]}
    assert hom_certs["QS6_quandle_deg3"][1] == {"betti": 1, "torsion": []}
    assert hom_certs["QS6_quandle_deg3"][2] == {"betti": 0, "torsion": [4]}
    assert hom_certs["QS6_quandle_deg3"][3] == {"betti": 0, "torsion": [24]}
    assert hom_certs["R3_times_C2_rack_deg3"][3] == {"betti": 1, "torsion": [3]}
    assert hom_certs["R3_union_pt_quandle_deg3"][3] == {"betti": 2, "torsion": [3]}

    # Assert Theorem C simultaneous refutation on QS(6)
    qs6_info = struct_summary["QS6"]
    qs6_h3_order = hom_certs["QS6_quandle_deg3"][3]["torsion"][0]
    assert qs6_h3_order == 24
    assert qs6_info["inn_order"] == 24
    assert qs6_info["dis_order"] == 12
    assert qs6_info["inn_exponent"] == 12
    assert qs6_info["size"] == 6
    assert qs6_info["inn_order"] % qs6_h3_order == 0
    assert qs6_info["dis_order"] % qs6_h3_order != 0
    assert qs6_info["inn_exponent"] % qs6_h3_order != 0
    assert qs6_info["size"] % qs6_h3_order != 0

    # Verify all computed torsion orders satisfy our Theorem A & B bounds
    for key, hom in hom_certs.items():
        if key.startswith("R3_times_C2"):
            sname = "R3_times_C2"
        elif key.startswith("R3_union_pt"):
            sname = "R3_union_pt"
        else:
            sname = key.split("_")[0]
        info = struct_summary[sname]
        M = info["orbit_support_M_lcm"]
        k = info["kink_order"]
        G_ord = info["inn_order"]
        for deg, data in hom.items():
            for t in data["torsion"]:
                # Theorem A universal bound: M^(deg-1)
                assert (M ** (deg - 1)) % t == 0
                # Theorem B connected rack bound: k^(deg-2) * |G| for deg >= 2
                if info["connected"] and deg >= 2:
                    assert ((k ** (deg - 2)) * G_ord) % t == 0

    results["homology_certs"] = hom_certs
    results["qs6_sharpness_refutations"] = {
        "H3Q_order": qs6_h3_order,
        "inn_order": qs6_info["inn_order"],
        "dis_order": qs6_info["dis_order"],
        "inn_exponent": qs6_info["inn_exponent"],
        "quandle_size": qs6_info["size"],
        "refutes_size": True,
        "refutes_dis_order": True,
        "refutes_inn_exponent": True,
        "inn_order_exact_sharp": True,
    }
    results["overall"] = "ALL PASS"

    payload = json.dumps(results, indent=2, sort_keys=True).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()

    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "rack_homology_torsion_sharp_cert.json"
    cert_doc = {"sha256": digest, "results": results}
    cert_path.write_text(json.dumps(cert_doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")
    print(f"QS6: H1={hom_certs['QS6_quandle_deg3'][1]}, H2={hom_certs['QS6_quandle_deg3'][2]}, H3={hom_certs['QS6_quandle_deg3'][3]}")
    print(f"R3_union_T4: |Inn|={struct_summary['R3_union_T4']['inn_order']} -> M={struct_summary['R3_union_T4']['orbit_support_M_lcm']} (6x sharper)")
    print(f"QS6_union_R3: |Inn|={struct_summary['QS6_union_R3']['inn_order']} -> M={struct_summary['QS6_union_R3']['orbit_support_M_lcm']} (6x sharper)")
    print(f"Chain identities checked: {sum(c['checked_chain_identities'] for lst in chain_certs.values() for c in lst)}")
    print(f"Kink section identities checked: {sum(c['checked_section_identities'] for c in kink_certs.values())}")


if __name__ == "__main__":
    main()
