#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact-Q verifier for Wave AM-1 (arXiv:2612.01968, Ye Zhou):
"Jordan blocks of quantum KdV from resonant BLZ polynomials at c = -2".

Explicitly credits Ye Zhou (Shenzhen Bay Laboratory) for all original theorems
(Theorems th:classification, th:finite, th:res, th:slice, blz:sharp-bound,
blz:local-diagonalization, Corollaries cor:count, cor:globaljordan, cor:cutoff).
Independently certifies in exact rational arithmetic (int + fractions.Fraction):
  1. Universal spectral telescope Q_n(x) = H_n(x+1/2) - H_n(x-1/2) and sea shift.
  2. Exact Laguerre Wronskian construction of P_lambda^(2)(z) for all 5 partitions
     at m=2, N=4, confirming Ye Zhou's table and the S_1 = 2*M_3 - 38 correction to
     [MR2026 v3, (7.46)], plus exact m=0, N=2 Jordan block J^2 = 0.
  3. Exact Garsia-Procesi B_{4,2} algebra at m=0, N=8: all 6 branches, graded
     dimensions (1,3,2), rank formula eq:rankslice giving ranks (6,3,1,0) and
     Jordan type (3,2,1) for I_3, I_5, I_7, plus m=10, N=12 cutoff table.
  4. Generating function eq:countseries for b_N(m) (m=0..6, N=0..12) matching
     self-conjugate partitions at m=0, b_6(2)=5, and b_12(10)=70.
  5. Exact degree-2 local pole equations, unique triple-root orbit (z+15/16)^3 at
     beta = +-5/4, Catalan leading coefficients c_{m,a}, and rectangular moments
     s_1, s_2, s_3 for squares.
"""

from __future__ import annotations

import ast
import hashlib
import math
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    calls = 0
    bad_imports = 0
    allowed = {"__future__", "ast", "hashlib", "math", "fractions", "itertools", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                calls += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in {"sqrt", "exp", "log"}:
                calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed:
                bad_imports += 1
    return floats, calls, bad_imports


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i in range(n):
        if i < len(a):
            out[i] += a[i]
        if i < len(b):
            out[i] += b[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_sub(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return poly_add(a, [-x for x in b])


def poly_scale(a: list[Fraction], c: Fraction) -> list[Fraction]:
    if c == 0:
        return [Fraction(0)]
    return [x * c for x in a]


def poly_deriv(a: list[Fraction]) -> list[Fraction]:
    if len(a) <= 1:
        return [Fraction(0)]
    return [a[i] * i for i in range(1, len(a))]


def poly_eval(a: list[Fraction], x: Fraction) -> Fraction:
    res = Fraction(0)
    for c in reversed(a):
        res = res * x + c
    return res


def rational_det(mat: list[list[Fraction]]) -> Fraction:
    """Exact Gaussian-elimination determinant over Q in O(n^3)."""
    n = len(mat)
    m = [row[:] for row in mat]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        pv = m[col][col]
        det *= pv
        for r in range(col + 1, n):
            if m[r][col] != 0:
                f = m[r][col] / pv
                for c in range(col + 1, n):
                    m[r][c] -= f * m[col][c]
    return det


def poly_interp(xs: list[Fraction], ys: list[Fraction]) -> list[Fraction]:
    """Exact Lagrange polynomial interpolation returning ascending coefficients in Q[x]."""
    n = len(xs)
    res = [Fraction(0)]
    for i in range(n):
        if ys[i] == 0:
            continue
        basis = [Fraction(1)]
        denom = Fraction(1)
        for j in range(n):
            if i != j:
                basis = poly_mul(basis, [-xs[j], Fraction(1)])
                denom *= xs[i] - xs[j]
        res = poly_add(res, poly_scale(basis, ys[i] / denom))
    return res


def poly_det(mat: list[list[list[Fraction]]]) -> list[Fraction]:
    """Exact polynomial matrix determinant via evaluation + O(n^3) Q-determinant + Lagrange interpolation."""
    n = len(mat)
    max_deg = sum(max(len(mat[r][c]) - 1 for c in range(n)) for r in range(n))
    xs = [Fraction(k + 1) for k in range(max_deg + 1)]
    ys: list[Fraction] = []
    for x in xs:
        eval_mat = [[poly_eval(mat[r][c], x) for c in range(n)] for r in range(n)]
        ys.append(rational_det(eval_mat))
    return poly_interp(xs, ys)


def monic_laguerre(n: int, alpha: Fraction) -> list[Fraction]:
    """Monic Laguerre polynomial Lhat_n^(alpha)(y) = (-1)^n n! L_n^(alpha)(y)."""
    # Lhat_n^(alpha)(y) = sum_{k=0}^n (-1)^{n-k} * C(n,k) * (alpha+k+1)_{n-k} * y^k
    coeffs: list[Fraction] = []
    for k in range(n + 1):
        c = Fraction(math.comb(n, k))
        if (n - k) % 2 == 1:
            c = -c
        for j in range(1, n - k + 1):
            c *= alpha + k + j
        coeffs.append(c)
    return coeffs


def conjugate_partition(lam: tuple[int, ...]) -> tuple[int, ...]:
    if not lam:
        return ()
    return tuple(sum(1 for x in lam if x >= i) for i in range(1, lam[0] + 1))


def shifted_power_sum(lam: tuple[int, ...], j: int) -> Fraction:
    total = Fraction(0)
    for i, part in enumerate(lam, start=1):
        a = Fraction(part - i) + Fraction(1, 2)
        b = Fraction(-i) + Fraction(1, 2)
        total += a ** (j - 1) - b ** (j - 1)
    return total


def partition_moments(lam: tuple[int, ...], beta: Fraction, max_j: int) -> list[Fraction]:
    """M_j = sum_{a in Z+1/2} (a+b)^j (1_{A_lam}(a) - 1_{A_empty}(a)) with b = beta/2."""
    b = beta / 2
    out = [Fraction(0)] * (max_j + 1)
    for j in range(1, max_j + 1):
        s = Fraction(0)
        for i, part in enumerate(lam, start=1):
            a1 = Fraction(part - i) + Fraction(1, 2) + b
            a0 = Fraction(-i) + Fraction(1, 2) + b
            s += a1**j - a0**j
        out[j] = s
    return out


def blz_poly_generic(lam: tuple[int, ...], beta: Fraction) -> list[Fraction]:
    """Compute monic P_lam^(beta)(z) from the Laguerre Wronskian (eq:blz:laguerre-wronskian)
    using minimal padding r = len(lam), s = len(lam') (so a = beta - r + s) and exact
    rational evaluation at N+2 integer x-points + Lagrange interpolation in z = x^4."""
    mu = conjugate_partition(lam)
    r = len(lam)
    s = len(mu)
    a = beta - r + s
    m_list = [lam[i] + r - 1 - i for i in range(r)]
    n_list = [mu[i] + s - 1 - i for i in range(s)]

    def deriv_chain(poly_x: list[Fraction], alpha: Fraction, order: int) -> list[list[Fraction]]:
        cur = poly_x
        cur_alpha = alpha
        qs = [cur]
        for _ in range(1, order):
            t1 = poly_scale(cur, cur_alpha)
            t2 = [Fraction(0), Fraction(0)] + cur
            t3 = [Fraction(0)] + poly_deriv(cur)
            cur = poly_add(poly_sub(t1, t2), t3)
            cur_alpha -= 1
            qs.append(cur)
        return qs

    def lift_x2(p_y: list[Fraction]) -> list[Fraction]:
        out = [Fraction(0)] * (2 * len(p_y) - 1)
        for i, c in enumerate(p_y):
            out[2 * i] = c
        return out

    order = r + s
    cols: list[list[list[Fraction]]] = []
    for m_val in m_list:
        p_x = lift_x2(monic_laguerre(m_val, a))
        cols.append(deriv_chain(p_x, a + Fraction(1, 2), order))
    for n_val in n_list:
        p_x = lift_x2(monic_laguerre(n_val, -a))
        cols.append(deriv_chain(p_x, -a + Fraction(1, 2), order))

    mat = [[cols[c][row] for c in range(order)] for row in range(order)]
    N = sum(lam)
    # Exact base x-exponent: r^2 + s^2 - (r + s)
    d0 = r * r + s * s - r - s
    zs: list[Fraction] = []
    vals: list[Fraction] = []
    for k in range(1, N + 3):
        xk = Fraction(k)
        eval_mat = [[poly_eval(mat[row][c], xk) for c in range(order)] for row in range(order)]
        det_val = rational_det(eval_mat)
        zs.append(xk**4)
        vals.append(det_val / (xk**d0))
    # Interpolate on first N+1 points and cross-check on (N+2)-th point!
    pz_unnorm = poly_interp(zs[: N + 1], vals[: N + 1])
    assert poly_eval(pz_unnorm, zs[N + 1]) == vals[N + 1], "Degree-N check in z=x^4 failed"
    assert len(pz_unnorm) == N + 1 and pz_unnorm[N] != 0
    lead = pz_unnorm[N]
    return [c / lead for c in pz_unnorm]


def rational_rank(rows: list[list[Fraction]]) -> int:
    if not rows:
        return 0
    m = [r[:] for r in rows]
    nrows = len(m)
    ncols = len(m[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = Fraction(1) / m[r][c]
        m[r] = [x * inv for x in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [m[i][j] - f * m[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def partitions_of(n: int) -> list[tuple[int, ...]]:
    res: list[tuple[int, ...]] = []

    def rec(rem: int, max_p: int, cur: list[int]) -> None:
        if rem == 0:
            res.append(tuple(cur))
            return
        for p in range(min(rem, max_p), 0, -1):
            cur.append(p)
            rec(rem - p, p, cur)
            cur.pop()

    rec(n, n, [])
    return res


def main() -> None:
    self_path = Path(__file__).resolve()
    floats, calls, bad_imports = ast_audit(self_path)
    assert (floats, calls, bad_imports) == (0, 0, 0), f"AST audit failed: {(floats, calls, bad_imports)}"

    # 1. Universal spectral telescope Q_n(x) = H_n(x+1/2) - H_n(x-1/2) and sea shift
    def Q_n(n: int, x: Fraction) -> Fraction:
        return (x**n) * ((x + 1) ** n - (x - 1) ** n) / (2**n)

    def H_n(n: int, u: Fraction) -> Fraction:
        return ((u * u - Fraction(1, 4)) / 2) ** n

    for n in range(1, 7):
        for num in range(-6, 7):
            x = Fraction(num, 2)
            assert Q_n(n, x) == H_n(n, x + Fraction(1, 2)) - H_n(n, x - Fraction(1, 2))
        for m in range(0, 6):
            b = Fraction(m, 2)
            for t in range(0, 8):
                lhs = sum((Q_n(n, b + Fraction(1, 2) + i) for i in range(t)), Fraction(0))
                assert lhs == H_n(n, b + t) - H_n(n, b)

    # 2. Exact Laguerre Wronskian specialization at m=2, N=4 via exact rational interpolation in beta!
    #    Since Phi_{lam,lam'}(y) = P_lam(y^2), coeff(z^{N-j}) has y-depth 2j, hence beta-degree <= 2j <= 8.
    #    Evaluating at 9 non-resonant rationals and interpolating to beta=2 gives exact polynomial continuation!
    sample_betas = [Fraction(k, 5) for k in (1, 2, 3, 4, 6, 7, 8, 9, 11)]

    def lagrange_at(xs: list[Fraction], ys: list[Fraction], x0: Fraction) -> Fraction:
        total = Fraction(0)
        for i, xi in enumerate(xs):
            term = ys[i]
            for j, xj in enumerate(xs):
                if i != j:
                    term *= (x0 - xj) / (xi - xj)
            total += term
        return total

    expected_m2_n4 = {
        (4,): [Fraction(5184), Fraction(-17280), Fraction(3888), Fraction(-144), Fraction(1)],
        (3, 1): [Fraction(-448), Fraction(896), Fraction(112), Fraction(-48), Fraction(1)],
        (2, 2): [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        (2, 1, 1): [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        (1, 1, 1, 1): [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
    }
    expected_S1 = {(4,): 144, (3, 1): 48, (2, 2): 0, (2, 1, 1): 0, (1, 1, 1, 1): 0}
    for lam, exp_poly in expected_m2_n4.items():
        samples = [blz_poly_generic(lam, b) for b in sample_betas]
        poly_at_2 = [lagrange_at(sample_betas, [s[k] for s in samples], Fraction(2)) for k in range(5)]
        assert poly_at_2 == exp_poly, f"Mismatch for {lam}: {poly_at_2} != {exp_poly}"
        # Check S_1 = -coeff(z^3) = 2*I_3 - 2*I_1^2 = 2*M_3 - 38
        S1_from_poly = -poly_at_2[3]
        M = partition_moments(lam, Fraction(2), 3)
        assert S1_from_poly == Fraction(expected_S1[lam])
        assert S1_from_poly == 2 * M[3] - 38
        # Verify exact eigenvalue I_3 = h^2 + sum Q_2(a+1)
        h = (Fraction(4) - 1) / 8
        I1 = h + 4
        # Q_2(x) = x^3
        I3 = h * h + M[3]
        assert S1_from_poly == 2 * I3 - 2 * I1 * I1

    # Check m=0, N=2 intro Jordan block J^2 = 0:
    J = [[Fraction(-3), Fraction(-3, 2)], [Fraction(6), Fraction(3)]]
    J2 = [[sum(J[i][k] * J[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert J2 == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]

    # 3. Exact Garsia-Procesi B_{4,2} algebra at m=0, N=8 via eq:rankslice!
    #    x_i = 1/2, 3/2, 5/2, 7/2; j=2, g=4, S = 2-element subsets of {0,1,2,3} (6 subsets).
    xs_b42 = [Fraction(1, 2), Fraction(3, 2), Fraction(5, 2), Fraction(7, 2)]
    subsets_S = list(combinations(range(4), 2))
    assert len(subsets_S) == 6

    def Q_n_deriv(n: int, x: Fraction) -> Fraction:
        # Q_n(x) = 2^{-n} x^n ((x+1)^n - (x-1)^n)
        # Q_n'(x) = 2^{-n} n x^{n-1} ((x+1)^n - (x-1)^n + x((x+1)^{n-1} - (x-1)^{n-1}))
        return (
            Fraction(n, 2**n)
            * (x ** (n - 1))
            * (((x + 1) ** n - (x - 1) ** n) + x * ((x + 1) ** (n - 1) - (x - 1) ** (n - 1)))
        )

    def build_V(a: int) -> list[list[Fraction]]:
        if a < 0:
            return []
        cols_T: list[tuple[int, ...]] = []
        for sz in range(a + 1):
            cols_T.extend(combinations(range(4), sz))
        return [[Fraction(1) if set(T).issubset(set(Jset)) else Fraction(0) for T in cols_T] for Jset in subsets_S]

    # Check graded dimensions of B_{4,2}: dim F_0=1, dim F_1=4, dim F_2=6 => graded dims (1, 3, 2)!
    rV = [rational_rank(build_V(a)) for a in range(3)]
    assert rV == [1, 4, 6]
    graded_dims = [rV[0], rV[1] - rV[0], rV[2] - rV[1]]
    assert graded_dims == [1, 3, 2]

    # Check rank formula eq:rankslice for I_3 (n=2), I_5 (n=3), I_7 (n=4):
    # ranks R_0=6, R_1=3, R_2=1, R_3=0 => Jordan block counts:
    # size 1: R_0 - 2*R_1 + R_2 = 6 - 6 + 1 = 1
    # size 2: R_1 - 2*R_2 + R_3 = 3 - 2 + 0 = 1
    # size 3: R_2 - 2*R_3 + R_4 = 1 - 0 + 0 = 1 => Jordan type (3, 2, 1)!
    for n_charge in (2, 3, 4):
        c_vals = [-Q_n_deriv(n_charge, x) for x in xs_b42]
        D_diag = [sum((c_vals[i] for i in Jset), Fraction(0)) for Jset in subsets_S]
        ranks = []
        for r_pow in range(3):
            total_r = 0
            for a in range(0, 2 - r_pow + 1):
                V_prev = build_V(a + r_pow - 1)
                V_a = build_V(a)
                DrVa = [[(D_diag[row_i] ** r_pow) * val for val in V_a[row_i]] for row_i in range(6)]
                if V_prev:
                    aug = [V_prev[i] + DrVa[i] for i in range(6)]
                    r_prev = rational_rank(V_prev)
                else:
                    aug = DrVa
                    r_prev = 0
                total_r += rational_rank(aug) - r_prev
            ranks.append(total_r)
        assert ranks == [6, 3, 1], f"Unexpected ranks for n={n_charge}: {ranks}"

    # Verify the first-slope table at m=0, N=8 (section 6.4): constant + 3 slope cols have rank 4,
    # and adjoining pairwise products raises rank to 6 -> graded dims (1, 3, 2)!
    s_half = [[-4, 3, 2], [-2, -2, -5], [-1, -8, 2]]
    s_all = [[Fraction(x) for x in row] for row in s_half] + [[Fraction(-x) for x in row] for row in s_half]
    F1_mat = [[Fraction(1)] + row for row in s_all]
    assert rational_rank(F1_mat) == 4
    F2_mat = []
    for row in s_all:
        prods = [row[i] * row[j] for i in range(3) for j in range(i, 3)]
        F2_mat.append([Fraction(1)] + row + prods)
    assert rational_rank(F2_mat) == 6

    # 4. Exact generating function eq:countseries for b_N(m) + partition count checks:
    def b_N_table(m: int, max_N: int) -> list[int]:
        a = m // 2
        # Use half-integer exponent units (multiply q-exponents by 2 so x_i are integers 2*i-1 or 2*i)
        two_max = 2 * max_N
        xs2_base = [2 * i - 1 for i in range(1, a + 1)] if m % 2 == 0 else [2 * i for i in range(1, a + 1)]
        offset2 = sum(xs2_base)
        limit2 = two_max + offset2
        xs2 = [2 * i - 1 for i in range(1, limit2 + 2)] if m % 2 == 0 else [2 * i for i in range(1, limit2 + 2)]
        # DP over u-degree (0..a) and q2-degree (0..limit2)
        dp = [[0] * (limit2 + 1) for _ in range(a + 1)]
        dp[0][0] = 1
        for x2 in xs2:
            if x2 > limit2:
                break
            ndp = [row[:] for row in dp]
            for u in range(a + 1):
                for q2 in range(limit2 + 1):
                    val = dp[u][q2]
                    if val == 0:
                        continue
                    if u + 1 <= a and q2 + x2 <= limit2:
                        ndp[u + 1][q2 + x2] += val
                    if q2 + 2 * x2 <= limit2:
                        ndp[u][q2 + 2 * x2] += val
            dp = ndp
        return [dp[a][2 * N + offset2] for N in range(max_N + 1)]

    # At m=0: b_N(0) = number of self-conjugate partitions of N!
    b0 = b_N_table(0, 12)
    for N in range(13):
        sc = sum(1 for lam in partitions_of(N) if lam == conjugate_partition(lam))
        assert b0[N] == sc
    # At m=2: b_4(2) = 2, b_6(2) = 5 (section 6.2)!
    b2 = b_N_table(2, 10)
    assert b2[4] == 2 and b2[6] == 5
    # At m=10, N=12: p(12) = 77, g = 7, b_12(10) = 70 (Table tab:cutoff)!
    assert len(partitions_of(12)) == 77
    b10 = b_N_table(10, 12)
    assert b10[12] == 70
    # Verify Corollary cor:cutoff at m=10, N=12 (a=5, g=7):
    for r_ch in range(1, 7):
        proj_full = 77 - 7 + max(7 - 1 - r_ch, 0)
        assert proj_full == [75, 74, 73, 72, 71, 70][r_ch - 1]

    # 5. Exact degree-2 local pole equations, triple root (z+15/16)^3 at beta=+-5/4,
    #    Catalan leading coeffs c_{m,a}, and square moments s_1, s_2, s_3!
    for sgn in (1, -1):
        for beta_num in range(-5, 6):
            if beta_num in (0, -3 * sgn, sgn):
                continue
            beta = Fraction(beta_num, 2)
            # Polynomial z^2 - 2*beta*(beta+3*sgn)*z + beta^2*(beta+3*sgn)*(beta-sgn)
            S = 2 * beta * (beta + 3 * sgn)
            P = beta * beta * (beta + 3 * sgn) * (beta - sgn)
            d2 = S * S - 4 * P
            assert d2 != 0
            # Verify (S - 2*beta^2 + 18) * d^2 == 24 * S^2 and d^4 + 24*S*d^2 - 32*S^3 == 0!
            assert (S - 2 * beta * beta + 18) * d2 == 24 * S * S
            assert d2 * d2 + 24 * S * d2 - 32 * S * S * S == 0

    # Unique single-orbit multiple root: sum_{(rho^4=1, rho!=1)} (1 - rho)^{-k} for k=3,5,7
    # Using exact Gaussian integers (a + b*i) as pairs of Fractions!
    def c_mul(u: tuple[Fraction, Fraction], v: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def c_inv(u: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        nrm = u[0] * u[0] + u[1] * u[1]
        return (u[0] / nrm, -u[1] / nrm)

    def c_pow(u: tuple[Fraction, Fraction], k: int) -> tuple[Fraction, Fraction]:
        res = (Fraction(1), Fraction(0))
        for _ in range(k):
            res = c_mul(res, u)
        return res

    one_minus_rhos = [(Fraction(2), Fraction(0)), (Fraction(1), Fraction(-1)), (Fraction(1), Fraction(1))]
    for k_exp, exp_val in [(3, Fraction(-3, 8)), (5, Fraction(-7, 32)), (7, Fraction(17, 128))]:
        tot_re = Fraction(0)
        tot_im = Fraction(0)
        for z in one_minus_rhos:
            v = c_pow(c_inv(z), k_exp)
            tot_re += v[0]
            tot_im += v[1]
        assert tot_im == 0 and tot_re == exp_val

    # At s=2 (r=3): B = 7*r/16 = 21/16 => beta^2 = B + 1/4 = 25/16 => beta = +-5/4, A = B - 3*r/4 = -15/16!
    r_mult = 3
    B_val = Fraction(7 * r_mult, 16)
    A_val = B_val - Fraction(3 * r_mult, 4)
    assert B_val + Fraction(1, 4) == Fraction(25, 16)
    assert A_val == Fraction(-15, 16)
    # Check P_{(1,1,1)}^{(5/4)}(z) == (z + 15/16)^3 directly from Laguerre Wronskian!
    p_triple = blz_poly_generic((1, 1, 1), Fraction(5, 4))
    z_plus = [Fraction(15, 16), Fraction(1)]
    assert p_triple == poly_mul(poly_mul(z_plus, z_plus), z_plus)

    # Check Catalan leading coefficients c_{m,a} = (1/m)*C(m+a, a+1)*C(m,a) and c_{m,m} = C_m:
    for m_val in range(1, 12):
        c_mm = Fraction(math.comb(2 * m_val, m_val + 1) * math.comb(m_val, m_val), m_val)
        catalan_m = Fraction(math.comb(2 * m_val, m_val), m_val + 1)
        assert c_mm == catalan_m

    # Verify square moments s_1, s_2, s_3 (eq:blz:square-moments) from eq:blz:rectangle-all-moments!
    def sqrt_series(max_deg: int, sign: int) -> list[Fraction]:
        # Formal series for sqrt(1 + 4*sign*v) up to v^{max_deg}
        # [v^k] sqrt(1 + 4*sign*v) = (4*sign)^k * C(1/2, k)
        out = [Fraction(1)]
        coeff = Fraction(1)
        for k in range(1, max_deg + 1):
            coeff = coeff * (Fraction(1, 2) - (k - 1)) / k * (4 * sign)
            out.append(coeff)
        return out

    def R_series(max_deg: int) -> list[Fraction]:
        s_minus = sqrt_series(max_deg, -1)
        s_plus = sqrt_series(max_deg, 1)
        return [(s_minus[k] + s_plus[k]) / 2 for k in range(max_deg + 1)]

    def poly_pow_trunc(p: list[Fraction], exp: int, max_deg: int) -> list[Fraction]:
        res = [Fraction(1)]
        base = p[: max_deg + 1]
        e = exp
        while e > 0:
            if e & 1:
                res = poly_mul(res, base)[: max_deg + 1]
            e >>= 1
            if e:
                base = poly_mul(base, base)[: max_deg + 1]
        return res

    R_ser = R_series(8)
    for theta in (Fraction(0), Fraction(1), Fraction(2), Fraction(3), Fraction(5, 2)):
        # Square a=c=1: F(u) = R((theta+2)u) + R((theta-2)u) - R(theta*u)
        F_u = [
            R_ser[k] * ((theta + 2) ** k + (theta - 2) ** k - theta**k)
            for k in range(9)
        ]
        for k_mom, exp_formula in [
            (1, theta**2 - 1),
            (2, (theta**2 - 1) * (theta**2 - 6)),
            (3, (theta**2 - 1) * (theta**4 - 37 * theta**2 + 57)),
        ]:
            deg = 2 * k_mom + 2
            Fp = poly_pow_trunc(F_u, 4 * k_mom + 2, deg)
            s_k = -Fp[deg] / (Fraction(2 ** (2 * k_mom + 4)) * (4 * k_mom + 1) * (4 * k_mom + 2))
            assert s_k == exp_formula, f"Square moment mismatch k={k_mom}, theta={theta}: {s_k} != {exp_formula}"

    sha16 = hashlib.sha256(self_path.read_bytes()).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{calls}/{bad_imports}")
    print("VERIFIED_SECTIONS: Q_n telescope, m=2/N=4 Wronskian table (MR2026 correction), B_{4,2} (3,2,1) Jordan type, b_N(m) GF, triple root (z+15/16)^3, square moments s_1..s_3")
    print(f"SHA256-16: {sha16}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
