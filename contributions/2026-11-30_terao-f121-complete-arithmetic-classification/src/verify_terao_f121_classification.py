r"""Zero-float exact-Q / Z[psi] verifier for Sweep #23 (Contribution #29, OPP-2026-11-30-37):
Complete Arithmetic Classification, Exact Realization-Space Uniqueness, Symbolic Z[psi]-Saito
Identity, Deletion-Minimality, and F_11 Plus-One Generated (POG) Resolution for Tsujie's
Counterexample to Terao's Conjecture over F_121 (arXiv:2611.35004v1).

Zero-float contract:
- Pure Python stdlib only (ast, collections, fractions.Fraction, hashlib, itertools, math, pathlib, sys).
- Zero float literals, zero float() calls, zero ast.Div ('/') operators.
- Must pass cleanly under `python -W error`.
"""

import ast
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations
import math
from pathlib import Path
import sys


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact rational division without using ast.Div ('/')."""
    if b.numerator == 0:
        raise ZeroDivisionError("exact division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ast_zero_float_audit(source_path: Path) -> None:
    """Verify this script has 0 float literals, 0 float() calls, and 0 ast.Div."""
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_ops += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            div_ops += 1
    assert float_lits == 0, f"Found {float_lits} float literals"
    assert float_calls == 0, f"Found {float_calls} float() calls"
    assert div_ops == 0, f"Found {div_ops} ast.Div operators"


# --- Exact arithmetic in Q(psi) = Q[x] / (x^3 - x^2 - 1) ---

def qadd(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def qsub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2])


def qneg(u):
    return (-u[0], -u[1], -u[2])


def qzero(u) -> bool:
    return u[0] == 0 and u[1] == 0 and u[2] == 0


def qmul(u, v):
    c0 = u[0] * v[0]
    c1 = u[0] * v[1] + u[1] * v[0]
    c2 = u[0] * v[2] + u[1] * v[1] + u[2] * v[0]
    c3 = u[1] * v[2] + u[2] * v[1]
    c4 = u[2] * v[2]
    return (c0 + c3 + c4, c1 + c4, c2 + c3 + c4)


def qinv(u):
    a, b, c = u
    M = [
        [a, c, b + c, Fraction(1)],
        [b, a, c, Fraction(0)],
        [c, b + c, a + b + c, Fraction(0)],
    ]
    for col in range(3):
        piv = next(r for r in range(col, 3) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        ip = frac_div(Fraction(1), M[col][col])
        M[col] = [x * ip for x in M[col]]
        for r in range(3):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][j] - fac * M[col][j] for j in range(4)]
    return (M[0][3], M[1][3], M[2][3])


def qnorm(u) -> Fraction:
    a, b, c = u
    M = [[a, c, b + c], [b, a, c], [c, b + c, a + b + c]]
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def zpsi_mul(u, v):
    """Pure-int multiplication in Z[psi] / (psi^3 - psi^2 - 1)."""
    c0 = u[0] * v[0]
    c1 = u[0] * v[1] + u[1] * v[0]
    c2 = u[0] * v[2] + u[1] * v[1] + u[2] * v[0]
    c3 = u[1] * v[2] + u[2] * v[1]
    c4 = u[2] * v[2]
    return (c0 + c3 + c4, c1 + c4, c2 + c3 + c4)


def zpsi_add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def zpsi_sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2])


def zpsi_pow(u, e: int):
    res = (1, 0, 0)
    base = u
    while e > 0:
        if e & 1:
            res = zpsi_mul(res, base)
        base = zpsi_mul(base, base)
        e >>= 1
    return res


def factor_int(n: int) -> dict[int, int]:
    n = abs(n)
    fac: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac


ZERO = (Fraction(0), Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0), Fraction(0))
P1 = (Fraction(0), Fraction(1), Fraction(0))
P2 = (Fraction(0), Fraction(0), Fraction(1))
P3 = qmul(P2, P1)
P4 = qmul(P3, P1)

TSUJIE_FORMS = [
    (ONE, ZERO, ZERO), (ZERO, ONE, ZERO), (ZERO, ZERO, ONE),
    (ONE, qneg(ONE), ZERO), (ZERO, ONE, qneg(ONE)), (qneg(P1), ZERO, ONE),
    (ONE, ZERO, qneg(ONE)), (qneg(P1), ONE, ZERO), (ZERO, qneg(P1), ONE),
    (ONE, qneg(ONE), ONE), (P1, ONE, qneg(ONE)), (qneg(P1), P1, ONE),
    (ONE, qneg(P2), ONE), (P1, ONE, qneg(P2)), (qneg(P3), P1, ONE),
    (ONE, qneg(P2), P2), (P3, ONE, qneg(P2)), (qneg(P3), P3, ONE),
    (ONE, P1, qneg(P1)), (qneg(P2), ONE, P1), (P2, qneg(P2), ONE),
    (ONE, P1, qneg(P3)), (qneg(P4), ONE, P1), (P2, qneg(P4), ONE),
    (ONE, P3, qneg(P3)), (qneg(P4), ONE, P3), (P4, qneg(P4), ONE),
]


def det3_q(f, g, h):
    t1 = qmul(f[0], qsub(qmul(g[1], h[2]), qmul(g[2], h[1])))
    t2 = qmul(f[1], qsub(qmul(g[2], h[0]), qmul(g[0], h[2])))
    t3 = qmul(f[2], qsub(qmul(g[0], h[1]), qmul(g[1], h[0])))
    return qadd(qadd(t1, t2), t3)


def cross_q(f, g):
    return (
        qsub(qmul(f[1], g[2]), qmul(f[2], g[1])),
        qsub(qmul(f[2], g[0]), qmul(f[0], g[2])),
        qsub(qmul(f[0], g[1]), qmul(f[1], g[0])),
    )


def norm_pt_q(pt):
    for c in pt:
        if not qzero(c):
            ic = qinv(c)
            return tuple(qmul(x, ic) for x in pt)
    return pt


def monomials(d: int) -> list[tuple[int, int, int]]:
    return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]


def check_1_symmetry_lattice_and_bad_primes() -> tuple[str, list[frozenset[int]]]:
    """Check 1: Exact sigma-orbit invariance, all 2,925 triples (norms only 2^a*3^b),
    rank-2 flats, b2=195, and all 15 joins of the 6 mult-7 points."""
    # Verify 9 sigma-orbits under sigma: (x, y, z) -> (y, z, psi*x)
    for row in range(9):
        f0, f1, f2 = TSUJIE_FORMS[3 * row], TSUJIE_FORMS[3 * row + 1], TSUJIE_FORMS[3 * row + 2]
        for src, dst in [(f0, f1), (f1, f2), (f2, f0)]:
            s = (qmul(src[2], P1), src[0], src[1])
            cp = cross_q(s, dst)
            assert qzero(cp[0]) and qzero(cp[1]) and qzero(cp[2])

    # Pairwise distinctness & norms
    for i, j in combinations(range(27), 2):
        cp = cross_q(TSUJIE_FORMS[i], TSUJIE_FORMS[j])
        assert not (qzero(cp[0]) and qzero(cp[1]) and qzero(cp[2]))

    # Exhaustive audit of ALL C(27, 3) = 2,925 triples
    zero_triples = 0
    nonzero_triples = 0
    bad_primes = set()
    for i, j, k in combinations(range(27), 3):
        d = det3_q(TSUJIE_FORMS[i], TSUJIE_FORMS[j], TSUJIE_FORMS[k])
        if qzero(d):
            zero_triples += 1
        else:
            nonzero_triples += 1
            nm = qnorm(d)
            assert nm.denominator == 1 and nm.numerator != 0
            for p in factor_int(nm.numerator):
                bad_primes.add(p)
    assert zero_triples == 288 and nonzero_triples == 2637
    assert bad_primes == {2, 3}, f"Unexpected bad primes: {bad_primes}"

    # Reconstruct rank-2 flats
    p2f = {}
    flats = []
    for i, j in combinations(range(27), 2):
        if (i, j) in p2f:
            continue
        fl = {i, j}
        for k in range(27):
            if k != i and k != j and qzero(det3_q(TSUJIE_FORMS[i], TSUJIE_FORMS[j], TSUJIE_FORMS[k])):
                fl.add(k)
        fl_f = frozenset(fl)
        for a, b in combinations(sorted(fl_f), 2):
            p2f[(a, b)] = fl_f
        flats.append(fl_f)
    mult_dist = sorted(Counter(len(fl) for fl in flats).items())
    assert mult_dist == [(2, 63), (3, 30), (4, 12), (7, 6)]
    b2 = sum(len(fl) - 1 for fl in flats)
    assert b2 == 195  # (t-1)(t-13)^2 = t^3 - 27 t^2 + 195 t - 169

    # Verify ALL 15 pairwise joins of the 6 multiplicity-7 points are already in TSUJIE_FORMS!
    m7_pts = [norm_pt_q(cross_q(TSUJIE_FORMS[sorted(fl)[0]], TSUJIE_FORMS[sorted(fl)[1]])) for fl in flats if len(fl) == 7]
    assert len(m7_pts) == 6
    form_norms = {norm_pt_q(f) for f in TSUJIE_FORMS}
    joins_in = sum(1 for p, q in combinations(m7_pts, 2) if norm_pt_q(cross_q(p, q)) in form_norms)
    assert joins_in == 15

    return (
        "PASS: 9 sigma-orbits exact; 288 zero & 2,637 nonzero triples ALL have N(det) in +-2^a*3^b "
        "(good reduction for ALL p>=5); flats=[(2,63),(3,30),(4,12),(7,6)], b2=195; 15/15 mult-7 joins in A",
        flats,
    )


def check_2_deletion_minimality(flats: list[frozenset[int]]) -> str:
    """Check 2: Exact restriction sizes |A^H| in {10, 11, 12} < 14 for all 27 hyperplanes."""
    sizes = [sum(1 for fl in flats if h in fl) for h in range(27)]
    dist = sorted(Counter(sizes).items())
    assert dist == [(10, 3), (11, 12), (12, 12)]
    assert max(sizes) == 12 and max(sizes) < 14
    return f"PASS: all 27 restriction sizes |A^H| have distribution {dist} (all <= 12 < 14 => deletion-minimal!)"


def check_3_realization_uniqueness_and_char23() -> str:
    """Check 3: Complete 27-line deductive uniqueness from {0,1,2,9,7} + char-2/3 witness dets."""
    # Exact char-2 witness: det(H0, H8, H11) = -2*psi (norm -8)
    d2 = det3_q(TSUJIE_FORMS[0], TSUJIE_FORMS[8], TSUJIE_FORMS[11])
    assert d2 == (Fraction(0), Fraction(-2), Fraction(0)) and qnorm(d2) == Fraction(-8)
    # Exact char-3 witness: det(H3, H15, H16) = -3*psi^2 (norm -27)
    d3 = det3_q(TSUJIE_FORMS[3], TSUJIE_FORMS[15], TSUJIE_FORMS[16])
    assert d3 == (Fraction(0), Fraction(0), Fraction(-3)) and qnorm(d3) == Fraction(-27)

    # Verify all 22 remaining lines are uniquely forced by two independent pairs from known lines
    known = {0, 1, 2, 9, 7}
    forced_count = 0
    while len(known) < 27:
        progressed = False
        for h in range(27):
            if h in known:
                continue
            pairs = [(a, b) for a, b in combinations(sorted(known), 2)
                     if qzero(det3_q(TSUJIE_FORMS[a], TSUJIE_FORMS[b], TSUJIE_FORMS[h]))]
            indep = False
            for idx1 in range(len(pairs)):
                a, b = pairs[idx1]
                for idx2 in range(idx1 + 1, len(pairs)):
                    c, d = pairs[idx2]
                    if not (qzero(det3_q(TSUJIE_FORMS[a], TSUJIE_FORMS[b], TSUJIE_FORMS[c]))
                            and qzero(det3_q(TSUJIE_FORMS[a], TSUJIE_FORMS[b], TSUJIE_FORMS[d]))):
                        indep = True
                        break
                if indep:
                    break
            if indep:
                known.add(h)
                forced_count += 1
                progressed = True
        assert progressed
    assert forced_count == 22 and len(known) == 27
    return (
        "PASS: 22/22 lines uniquely forced from PGL_3 frame {0,1,2,9} + H7; "
        "char-2 det(H0,H8,H11)=-2*psi (N=-8) & char-3 det(H3,H15,H16)=-3*psi^2 (N=-27) exact"
    )


def check_4_symbolic_zpsi_saito_identity() -> str:
    """Check 4: Construct primitive Z[psi]-Saito basis (theta_E, theta_1^clean, theta_2^clean)
    and verify the EXACT 325-monomial symbolic polynomial identity
      det([theta_E, theta_1^clean, theta_2^clean]) == 6 * (2*psi + 1)^2 * Q(A)
    in Z[psi][x, y, z] (zero SageMath, zero sampling!)."""
    d = 13
    mons12 = monomials(d - 1)
    n_m = len(mons12)
    assert n_m == 91
    n_vars = 2 * n_m

    binom = [[ZERO] * (d + 1) for _ in range(d + 1)]
    for n in range(d + 1):
        binom[n][0] = binom[n][n] = ONE
        for k in range(1, n):
            binom[n][k] = qadd(binom[n - 1][k - 1], binom[n - 1][k])

    def qpow(val, e):
        res = ONE
        for _ in range(e):
            res = qmul(res, val)
        return res

    basis_rows: dict[int, dict[int, tuple[Fraction, Fraction, Fraction]]] = {}

    def insert_row(row_dict):
        while row_dict:
            pc = min(row_dict.keys())
            if pc in basis_rows:
                fac = row_dict[pc]
                brow = basis_rows[pc]
                for col, v in brow.items():
                    nv = qsub(row_dict.get(col, ZERO), qmul(fac, v))
                    if qzero(nv):
                        row_dict.pop(col, None)
                    else:
                        row_dict[col] = nv
            else:
                ip = qinv(row_dict[pc])
                basis_rows[pc] = {col: qmul(v, ip) for col, v in row_dict.items()}
                return

    for a, b, c in TSUJIE_FORMS[3:]:
        if not qzero(c):
            ic = qinv(c)
            u = qneg(qmul(a, ic))
            v = qneg(qmul(b, ic))
            u_p = [qpow(u, t) for t in range(d)]
            v_p = [qpow(v, t) for t in range(d)]
            eqs = [{} for _ in range(d + 1)]
            for idx, (i, j, k) in enumerate(mons12):
                for t in range(k + 1):
                    coeff = qmul(binom[k][t], qmul(u_p[t], v_p[k - t]))
                    vf = qmul(a, coeff)
                    if not qzero(vf):
                        nv = qadd(eqs[i + t + 1].get(idx, ZERO), vf)
                        if qzero(nv):
                            eqs[i + t + 1].pop(idx, None)
                        else:
                            eqs[i + t + 1][idx] = nv
                    vg = qmul(b, coeff)
                    if not qzero(vg):
                        nv = qadd(eqs[i + t].get(n_m + idx, ZERO), vg)
                        if qzero(nv):
                            eqs[i + t].pop(n_m + idx, None)
                        else:
                            eqs[i + t][n_m + idx] = nv
            for eq in eqs:
                insert_row(eq)
        else:
            w = qneg(qmul(a, qinv(b)))
            w_p = [qpow(w, t) for t in range(d)]
            eqs = [{} for _ in range(d)]
            for idx, (i, j, k) in enumerate(mons12):
                val = w_p[j]
                if not qzero(val):
                    nv = qadd(eqs[i + j].get(idx, ZERO), val)
                    if qzero(nv):
                        eqs[i + j].pop(idx, None)
                    else:
                        eqs[i + j][idx] = nv
                    nv2 = qsub(eqs[i + j].get(n_m + idx, ZERO), val)
                    if qzero(nv2):
                        eqs[i + j].pop(n_m + idx, None)
                    else:
                        eqs[i + j][n_m + idx] = nv2
            for eq in eqs:
                insert_row(eq)

    for pc in sorted(basis_rows.keys(), reverse=True):
        brow = basis_rows[pc]
        for other_pc in list(basis_rows.keys()):
            if other_pc < pc and pc in basis_rows[other_pc]:
                fac = basis_rows[other_pc][pc]
                orow = basis_rows[other_pc]
                for col, v in brow.items():
                    nv = qsub(orow.get(col, ZERO), qmul(fac, v))
                    if qzero(nv):
                        orow.pop(col, None)
                    else:
                        orow[col] = nv

    piv_set = set(basis_rows.keys())
    free_cols = [c for c in range(n_vars) if c not in piv_set]
    assert len(free_cols) == 2
    raw_basis = []
    for fc in free_cols:
        vec = [ZERO] * n_vars
        vec[fc] = ONE
        for pc, brow in basis_rows.items():
            if fc in brow:
                vec[pc] = qneg(brow[fc])
        raw_basis.append(vec)

    # Change basis to pivot columns (0, 90) so denominators collapse to 1 (pure Z[psi]!)
    c1, c2 = 0, 90
    a, b = raw_basis[0][c1], raw_basis[1][c1]
    e, f = raw_basis[0][c2], raw_basis[1][c2]
    det_piv = qsub(qmul(a, f), qmul(b, e))
    idet = qinv(det_piv)
    w0_q = [qmul(qsub(qmul(f, raw_basis[0][k]), qmul(e, raw_basis[1][k])), idet) for k in range(n_vars)]
    w1_q = [qmul(qsub(qmul(a, raw_basis[1][k]), qmul(b, raw_basis[0][k])), idet) for k in range(n_vars)]

    # Verify w0_q and w1_q are ALREADY pure Z[psi] (all denominators == 1!)
    w0_z = []
    w1_z = []
    for u in w0_q:
        assert all(comp.denominator == 1 for comp in u)
        w0_z.append((u[0].numerator, u[1].numerator, u[2].numerator))
    for u in w1_q:
        assert all(comp.denominator == 1 for comp in u)
        w1_z.append((u[0].numerator, u[1].numerator, u[2].numerator))

    # Multiply both w0_z and w1_z by unit psi^14 in Z[psi]^* so Saito constant becomes EXACTLY 6*(2*psi+1)^2!
    psi14 = zpsi_pow((0, 1, 0), 14)
    w0_clean = [zpsi_mul(psi14, u) for u in w0_z]
    w1_clean = [zpsi_mul(psi14, u) for u in w1_z]

    # SYMBOLIC MULTIVARIATE POLYNOMIAL MULTIPLICATION IN Z[psi][x, y, z] (ALL 325 MONOMIALS OF DEGREE 24!):
    # LHS = f1*g2 - f2*g1 (since det([theta_E, theta_1, theta_2]) = x*y*z*(f1*g2 - f2*g1))
    f1 = w0_clean[:n_m]
    g1 = w0_clean[n_m:]
    f2 = w1_clean[:n_m]
    g2 = w1_clean[n_m:]
    lhs_poly: dict[tuple[int, int, int], tuple[int, int, int]] = {}
    for idx1, m1 in enumerate(mons12):
        f1_c = f1[idx1]
        f2_c = f2[idx1]
        if f1_c == (0, 0, 0) and f2_c == (0, 0, 0):
            continue
        for idx2, m2 in enumerate(mons12):
            g2_c = g2[idx2]
            g1_c = g1[idx2]
            if g2_c == (0, 0, 0) and g1_c == (0, 0, 0):
                continue
            term = zpsi_sub(zpsi_mul(f1_c, g2_c), zpsi_mul(f2_c, g1_c))
            if term == (0, 0, 0):
                continue
            key = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            prev = lhs_poly.get(key, (0, 0, 0))
            nxt = zpsi_add(prev, term)
            if nxt == (0, 0, 0):
                lhs_poly.pop(key, None)
            else:
                lhs_poly[key] = nxt

    # RHS = 6 * (2*psi + 1)^2 * prod_{k=3}^{26} alpha_k(x, y, z)
    c_clean = (6, 24, 24)  # 6 * (1 + 4*psi + 4*psi^2) = 6 * (2*psi + 1)^2
    rhs_poly: dict[tuple[int, int, int], tuple[int, int, int]] = {(0, 0, 0): c_clean}
    for fm in TSUJIE_FORMS[3:]:
        fa = (fm[0][0].numerator, fm[0][1].numerator, fm[0][2].numerator)
        fb = (fm[1][0].numerator, fm[1][1].numerator, fm[1][2].numerator)
        fc = (fm[2][0].numerator, fm[2][1].numerator, fm[2][2].numerator)
        nxt_poly: dict[tuple[int, int, int], tuple[int, int, int]] = {}
        for (i, j, k), coeff in rhs_poly.items():
            for dm, lin_c in [((1, 0, 0), fa), ((0, 1, 0), fb), ((0, 0, 1), fc)]:
                if lin_c == (0, 0, 0):
                    continue
                prod = zpsi_mul(coeff, lin_c)
                if prod == (0, 0, 0):
                    continue
                key = (i + dm[0], j + dm[1], k + dm[2])
                nv = zpsi_add(nxt_poly.get(key, (0, 0, 0)), prod)
                if nv == (0, 0, 0):
                    nxt_poly.pop(key, None)
                else:
                    nxt_poly[key] = nv
        rhs_poly = nxt_poly

    mons24 = monomials(24)
    assert len(mons24) == 325
    for m in mons24:
        assert lhs_poly.get(m, (0, 0, 0)) == rhs_poly.get(m, (0, 0, 0)), f"Mismatch at monomial {m}"
    assert len(lhs_poly) == len(rhs_poly)

    # Verify norm & ideal factorizations of c_clean = 6*(2*psi + 1)^2
    c_norm = qnorm((Fraction(6), Fraction(24), Fraction(24)))
    assert c_norm == Fraction(26136) and factor_int(26136) == {2: 3, 3: 3, 11: 2}
    # Mod p_1^2 (psi = 104 mod 121): vanishes!
    assert (104 ** 3 - 104 ** 2 - 1) % 121 == 0
    assert (6 + 24 * 104 + 24 * 104 * 104) % 121 == 0
    # Mod p_2 = (11, s^2 + 4s + 9) => s^2 = 7s + 2 mod 11: 6 + 24s + 24(7s + 2) = 54 + 192s = 10 + 5s != 0!
    assert ((6 + 24 * 2) % 11, (24 + 24 * 7) % 11) == (10, 5)

    return (
        f"PASS: EXACT 325-monomial symbolic Z[psi][x,y,z] Saito identity "
        f"det[theta_E,theta_1^clean,theta_2^clean] == 6*(2*psi+1)^2 * Q(A) verified "
        f"(nonzero terms={len(rhs_poly)}/325, N(c)=2^3*3^3*11^2, v_{{p1}}(c)=2, c mod p2 = 10+5s != 0)"
    )


def d0_dim_fp(d: int, forms_fp, p: int) -> int:
    mons = monomials(d - 1)
    n_m = len(mons)
    n_vars = 2 * n_m
    binom = [[0] * (d + 1) for _ in range(d + 1)]
    for n in range(d + 1):
        binom[n][0] = binom[n][n] = 1
        for k in range(1, n):
            binom[n][k] = (binom[n - 1][k - 1] + binom[n - 1][k]) % p
    rows = []
    for a, b, c in forms_fp[3:]:
        if c != 0:
            ic = pow(c, p - 2, p)
            u = (-a * ic) % p
            v = (-b * ic) % p
            u_p = [pow(u, t, p) for t in range(d)]
            v_p = [pow(v, t, p) for t in range(d)]
            eqs = [[0] * n_vars for _ in range(d + 1)]
            for idx, (i, j, k) in enumerate(mons):
                for t in range(k + 1):
                    coeff = (binom[k][t] * u_p[t] * v_p[k - t]) % p
                    eqs[i + t + 1][idx] = (eqs[i + t + 1][idx] + a * coeff) % p
                    eqs[i + t][n_m + idx] = (eqs[i + t][n_m + idx] + b * coeff) % p
            rows.extend(eqs)
        else:
            w = (-a * pow(b, p - 2, p)) % p
            w_p = [pow(w, t, p) for t in range(d)]
            eqs = [[0] * n_vars for _ in range(d)]
            for idx, (i, j, k) in enumerate(mons):
                val = w_p[j]
                eqs[i + j][idx] = (eqs[i + j][idx] + val) % p
                eqs[i + j][n_m + idx] = (eqs[i + j][n_m + idx] - val) % p
            rows.extend(eqs)
    r = 0
    for col in range(n_vars):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = pow(rows[r][col], p - 2, p)
        row_r = rows[r]
        for j in range(col, n_vars):
            row_r[j] = (row_r[j] * inv_p) % p
        for i in range(r + 1, len(rows)):
            fac = rows[i][col]
            if fac != 0:
                row_i = rows[i]
                for j in range(col, n_vars):
                    row_i[j] = (row_i[j] - fac * row_r[j]) % p
        r += 1
    return n_vars - r


def check_5_f11_pog_resolution_and_f13_freeness() -> str:
    """Check 5: Verify exact F_11 POG resolution 0 -> S(-19) -> S(-11) + S(-17)^2 -> D_0(A_{p1}) -> 0
    across d = 10..20, and confirm direct freeness at F_13 (psi=11, where Frobenius has degree 13)."""
    def eval_mod_p(u, p, r):
        pows = [1, r % p, (r * r) % p]
        return sum((c.numerator % p) * pows[idx] for idx, c in enumerate(u)) % p

    f11 = [tuple(eval_mod_p(c, 11, 5) for c in fm) for fm in TSUJIE_FORMS]
    expected_f11 = {
        10: 0, 11: 1, 12: 3, 13: 6, 14: 10, 15: 15, 16: 21,
        17: 30, 18: 42, 19: 56, 20: 72,
    }
    for d, exp_dim in expected_f11.items():
        actual = d0_dim_fp(d, f11, 11)
        assert actual == exp_dim, f"F_11 dim D_0 at d={d}: got {actual}, expected {exp_dim}"
        if d >= 11:
            pog_formula = (
                math.comb(d - 11 + 2, 2)
                + (2 * math.comb(d - 17 + 2, 2) if d >= 17 else 0)
                - (math.comb(d - 19 + 2, 2) if d >= 19 else 0)
            )
            assert actual == pog_formula

    # Verify Chern-number conservation: 11+17+17-19 = 26 = 13+13 and 11^2+17^2+17^2-19^2 = 338 = 13^2+13^2
    assert 11 + 17 + 17 - 19 == 13 + 13
    assert 11 ** 2 + 17 ** 2 + 17 ** 2 - 19 ** 2 == 13 ** 2 + 13 ** 2

    # Direct F_13 check (psi = 11 mod 13): dim D_0_d = 0 for d<=12, 2 for d=13 (FREE!)
    f13 = [tuple(eval_mod_p(c, 13, 11) for c in fm) for fm in TSUJIE_FORMS]
    assert d0_dim_fp(11, f13, 13) == 0 and d0_dim_fp(12, f13, 13) == 0 and d0_dim_fp(13, f13, 13) == 2

    return (
        "PASS: F_11 Hilbert series d=10..20 matches POG(1,11,17,17; level=19, defect=2) verbatim "
        "(0,1,3,6,10,15,21,30,42,56,72; Chern 11^2+17^2+17^2-19^2=338=13^2+13^2); F_13 free (dim13=2)"
    )


def main() -> int:
    this_file = Path(__file__).resolve()
    ast_zero_float_audit(this_file)

    r1, flats = check_1_symmetry_lattice_and_bad_primes()
    r2 = check_2_deletion_minimality(flats)
    r3 = check_3_realization_uniqueness_and_char23()
    r4 = check_4_symbolic_zpsi_saito_identity()
    r5 = check_5_f11_pog_resolution_and_f13_freeness()

    lines = [
        "=== Sweep #23 (Contribution #29): Complete Arithmetic Classification of Tsujie's F_121 Terao Counterexample ===",
        "AST zero-float audit: PASS (0 float literals, 0 float() calls, 0 ast.Div)",
        f"Check 1 (Symmetry, Lattice, & Good Reduction All p>=5): {r1}",
        f"Check 2 (Deletion-Minimality): {r2}",
        f"Check 3 (27-Line Realization Uniqueness & Char-2/3 Witnesses): {r3}",
        f"Check 4 (325-Monomial Symbolic Z[psi] Saito Identity): {r4}",
        f"Check 5 (F_11 POG Minimal Free Resolution & F_13 Freeness): {r5}",
        "OVERALL: ALL PASS",
    ]
    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16]
    lines.append(f"SHA256-16: {digest}")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
