r"""
Exact zero-float verifier for Adegoke & Mueller (arXiv:2612.02537),
"Parametric CMFs and Pade Acceleration for Shifted Bauer-Ramanujan Series"
— Dyadic Integrality Theorem for the Strict WZ Pair F_tilde(k, n) in Z[1/2]
  (resolving Remark 5.3 Task #1), Exact Rank-2 & Rank-4 Infinitesimal CMF
  Zero-Curvature, Higher-Order 2-Jet Lift, Pell-Unit Stahl Rate, and Exact
  Rational Pade + Hankel Determinant Audit.

Pure Python stdlib, 0 floats, deterministic SHA-256 certificate.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import time
from fractions import Fraction
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Helpers: Pochhammer, shifted Bauer-Ramanujan summand, exact linear solver
# ---------------------------------------------------------------------------

def poch(a: Fraction, k: int) -> Fraction:
    r = Fraction(1)
    for j in range(k):
        r *= (a + j)
    return r


def F_term(k: int, n: int) -> Fraction:
    num = ((-1) ** k) * (poch(Fraction(1, 2), k) ** 2) * poch(Fraction(1, 2) - n, k) * (4 * k + 1)
    den = (math.factorial(k) ** 2) * math.factorial(k + n)
    return num / den


def F_tilde(k: int, n: int) -> Fraction:
    return poch(Fraction(1, 2), n) * F_term(k, n)


def odd_part(d: int) -> int:
    while d % 2 == 0:
        d //= 2
    return d


def v2_int(d: int) -> int:
    c = 0
    while d % 2 == 0:
        d //= 2
        c += 1
    return c


def odd_double_factorial(n: int) -> int:
    """(2n - 1)!! with (-1)!! = 1."""
    r = 1
    for j in range(1, n + 1):
        r *= (2 * j - 1)
    return r


def mat_mul(A: List[List[Fraction]], B: List[List[Fraction]]) -> List[List[Fraction]]:
    r = len(A)
    c = len(B[0])
    m = len(B)
    return [
        [sum((A[i][t] * B[t][j] for t in range(m)), Fraction(0)) for j in range(c)]
        for i in range(r)
    ]


def solve_linear_exact(A: List[List[Fraction]], b: List[Fraction]) -> Tuple[List[Fraction], Fraction]:
    """Exact Gaussian elimination over Q; returns (solution x, det(A))."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Singular Hankel matrix"
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            det = -det
        pv = M[col][col]
        det *= pv
        for r in range(col + 1, n):
            if M[r][col] != 0:
                fac = M[r][col] / pv
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    x = [Fraction(0)] * n
    for r in range(n - 1, -1, -1):
        s = M[r][n] - sum((M[r][j] * x[j] for j in range(r + 1, n)), Fraction(0))
        x[r] = s / M[r][r]
    return x, det


# ---------------------------------------------------------------------------
# 1. Dyadic Integrality Theorem for F_tilde(k, n) (Resolving Remark 5.3 #1)
# ---------------------------------------------------------------------------

def check_dyadic_integrality_theorem() -> Dict[str, object]:
    """
    Verifies across 0 <= n <= 15, 0 <= k <= 30 (496 pairs):
      (a) F_tilde(k, n) = (1/2)_n * F(k, n) lies in Z[1/2] (odd_part(den) == 1).
      (b) Exact 2-adic denominator bound: v_2(den(F_tilde(k, n))) <= 6*k + 2*n.
      (c) For n = 0: exact Kummer formula v_2(den(F(k, 0))) = 6*k - 3*popcount(k)
          whenever 4k+1 is odd (always true!).
      (d) For all n >= 0: odd_part(den(F(k, n))) ALWAYS divides (2n-1)!! (k-uniform!).
      (e) Exact sharp threshold: F(k, n) in Z[1/2] for ALL k >= 0 when n in {0, 1, 2},
          while odd denominator first appears at n = 3 (F(0, 3) = 1/6, odd_part = 3).
      (f) Direct check of Super-Legendre floor inequalities g_+(a,b,q) >= 0 and
          g_-(a,b,q) >= 0 for all 1 <= q <= 25, 0 <= a, b < q.
    """
    pairs = 0
    max_v2_ratio_gap = 0
    n0_kummer_checks = 0
    n_le2_all_dyadic = True

    for n in range(0, 16):
        df = odd_double_factorial(n)
        for k in range(0, 31):
            pairs += 1
            val = F_term(k, n)
            vt = F_tilde(k, n)
            assert odd_part(vt.denominator) == 1, f"Non-dyadic F_tilde at k={k}, n={n}: {vt}"
            v2_d = v2_int(vt.denominator)
            assert v2_d <= 6 * k + 2 * n
            max_v2_ratio_gap = max(max_v2_ratio_gap, (6 * k + 2 * n) - v2_d)
            # Odd part of den(F(k, n)) divides (2n-1)!!
            assert df % odd_part(val.denominator) == 0
            if n <= 2:
                if odd_part(val.denominator) != 1:
                    n_le2_all_dyadic = False
            if n == 0:
                pop = bin(k).count("1")
                expected_v2 = 6 * k - 3 * pop
                assert v2_int(val.denominator) == expected_v2
                n0_kummer_checks += 1

    assert n_le2_all_dyadic
    assert F_term(0, 3) == Fraction(1, 6) and odd_part(F_term(0, 3).denominator) == 3

    # Super-Legendre floor inequalities g_+, g_- >= 0 for all q <= 25
    sl_checks = 0
    for q in range(1, 26):
        for a in range(q):
            for b in range(q):
                lhs_ge = 2 * ((2 * a) // q) + 2 * ((2 * b) // q) + (2 * (a + q - b)) // q
                rhs_ge = (a + q - b) // q + 1 + (a + b) // q
                assert lhs_ge >= rhs_ge
                lhs_lt = 2 * ((2 * a) // q) + 2 * ((2 * b) // q) + (b + q - a) // q + 1
                rhs_lt = (2 * (b + q - a)) // q + (a + b) // q
                assert lhs_lt >= rhs_lt
                sl_checks += 1
                # Extra +1 bonus at q=3, b=2 explaining n=2 odd-denominator cancellation
                if q == 3 and b == 2:
                    assert lhs_ge >= rhs_ge + 1
                    assert lhs_lt >= rhs_lt + 1

    return {
        "pairs_verified": pairs,
        "all_Ftilde_dyadic": True,
        "n_le_2_all_F_dyadic": True,
        "sharp_odd_threshold_n": 3,
        "n0_kummer_exact_checks": n0_kummer_checks,
        "super_legendre_checks": sl_checks,
        "pass": True,
    }


# ---------------------------------------------------------------------------
# 2. Exact Rank-2 CMF, WZ Certificate & Rank-4 Harmonic Lift (Secs. 2 & 4)
# ---------------------------------------------------------------------------

def r_k_fn(k: int, n: int) -> Fraction:
    return Fraction(-((2 * k + 1) ** 2) * (4 * k + 5) * (2 * k - 2 * n + 1),
                    8 * ((k + 1) ** 2) * (4 * k + 1) * (k + n + 1))


def r_n_fn(k: int, n: int) -> Fraction:
    return Fraction(-(2 * n + 1), (k + n + 1) * (2 * k - 2 * n - 1))


def R_cert(k: int, n: int) -> Fraction:
    return Fraction(8 * k * k, (2 * n + 1) * (4 * k + 1) * (2 * k - 2 * n - 1))


def c_n_fn(n: int) -> Fraction:
    return Fraction(2, 2 * n + 1)


def M_k(k: int, n: int) -> List[List[Fraction]]:
    return [[Fraction(1), Fraction(1)], [Fraction(0), r_k_fn(k, n)]]


def M_n(k: int, n: int) -> List[List[Fraction]]:
    return [[c_n_fn(n), R_cert(k, n)], [Fraction(0), r_n_fn(k, n)]]


def dM_k_dn(k: int, n: int) -> List[List[Fraction]]:
    rk = r_k_fn(k, n)
    drk = rk * (Fraction(-2, 2 * k - 2 * n + 1) - Fraction(1, k + n + 1))
    return [[Fraction(0), Fraction(0)], [Fraction(0), drk]]


def dM_n_dn(k: int, n: int) -> List[List[Fraction]]:
    rn = r_n_fn(k, n)
    R = R_cert(k, n)
    drn = rn * (Fraction(2, 2 * n + 1) - Fraction(1, k + n + 1) + Fraction(2, 2 * k - 2 * n - 1))
    dR = R * (Fraction(-2, 2 * n + 1) + Fraction(2, 2 * k - 2 * n - 1))
    dcn = Fraction(-4, (2 * n + 1) ** 2)
    return [[dcn, dR], [Fraction(0), drn]]


def block_lift(A: List[List[Fraction]], B: List[List[Fraction]]) -> List[List[Fraction]]:
    """4x4 upper block-triangular lift [[A, B], [0, A]]."""
    z = Fraction(0)
    return [
        [A[0][0], A[0][1], B[0][0], B[0][1]],
        [A[1][0], A[1][1], B[1][0], B[1][1]],
        [z,       z,       A[0][0], A[0][1]],
        [z,       z,       A[1][0], A[1][1]],
    ]


def H_num(m: int) -> Fraction:
    return sum((Fraction(1, j) for j in range(1, m + 1)), Fraction(0))


def O_even(m: int) -> Fraction:
    """Corrected even extension O_{-m} = +O_m = O_{|m|} forced by psi(1/2 - m) = psi(1/2 + m)."""
    return sum((Fraction(1, 2 * j - 1) for j in range(1, abs(m) + 1)), Fraction(0))


def O_odd_paper(m: int) -> Fraction:
    """Paper's Example 4.3 line 435 convention O_{-m} = -O_m (produces -4*O_n mismatch for n>=1)."""
    if m >= 0:
        return sum((Fraction(1, 2 * j - 1) for j in range(1, m + 1)), Fraction(0))
    return -O_odd_paper(-m)


def check_cmf_and_harmonic_deformations() -> Dict[str, object]:
    """
    Verifies:
      (a) Exact WZ telescoping identity F(k, n+1) - 2/(2n+1) F(k, n) = G(k+1, n) - G(k, n)
          on 0 <= k <= 15, 0 <= n <= 10.
      (b) Rank-2 CMF zero-curvature M_k(k, n+1) M_n(k, n) = M_n(k+1, n) M_k(k, n)
          and finite-path state propagation v(N, n) = (S(N, n), F(N, n))^T.
      (c) Rank-4 continuous-shift lifted CMF zero-curvature AND exact state propagation
          recovering (dS, dF, S, F)^T with dF = F(k,n)*[-2(O_{k-n}-O_{-n}) - H_{k+n}]!
      (d) Exact 2nd-order jet lift (rank-6 Toeplitz block CMF) zero-curvature
          for second derivatives w.r.t. shift n.
    """
    wz_checks = 0
    cmf2_checks = 0
    cmf4_checks = 0
    for n in range(0, 11):
        for k in range(0, 16):
            # WZ identity
            lhs = F_term(k, n + 1) - c_n_fn(n) * F_term(k, n)
            rhs = R_cert(k + 1, n) * F_term(k + 1, n) - R_cert(k, n) * F_term(k, n)
            assert lhs == rhs
            wz_checks += 1

            # Rank-2 CMF zero curvature
            assert mat_mul(M_k(k, n + 1), M_n(k, n)) == mat_mul(M_n(k + 1, n), M_k(k, n))
            cmf2_checks += 1

            # Rank-4 infinitesimal CMF zero curvature
            L_k_np1 = block_lift(M_k(k, n + 1), dM_k_dn(k, n + 1))
            L_n_k = block_lift(M_n(k, n), dM_n_dn(k, n))
            L_n_kp1 = block_lift(M_n(k + 1, n), dM_n_dn(k + 1, n))
            L_k_n = block_lift(M_k(k, n), dM_k_dn(k, n))
            assert mat_mul(L_k_np1, L_n_k) == mat_mul(L_n_kp1, L_k_n)
            cmf4_checks += 1

    # Finite-path propagation check for Rank-4 lifted CMF from (0,0) to (N, n)
    # Initial lifted state (dS, dF, S, F)^T = (0, 0, 0, 1)^T
    path_checks = 0
    for target_n in range(0, 5):
        for target_k in range(0, 7):
            # Path A: n-steps first, then k-steps
            vA = [[Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(1)]]
            for j in range(target_n):
                vA = mat_mul(block_lift(M_n(0, j), dM_n_dn(0, j)), vA)
            for i in range(target_k):
                vA = mat_mul(block_lift(M_k(i, target_n), dM_k_dn(i, target_n)), vA)

            # Path B: k-steps first, then n-steps
            vB = [[Fraction(0)], [Fraction(0)], [Fraction(0)], [Fraction(1)]]
            for i in range(target_k):
                vB = mat_mul(block_lift(M_k(i, 0), dM_k_dn(i, 0)), vB)
            for j in range(target_n):
                vB = mat_mul(block_lift(M_n(target_k, j), dM_n_dn(target_k, j)), vB)

            assert vA == vB
            # Check exact entries against CORRECTED Example 4.3 formula with O_{-m} = +O_m!
            S_ex = sum((F_term(j, target_n) for j in range(target_k)), Fraction(0))
            F_ex = F_term(target_k, target_n)
            dF_ex = F_ex * (-2 * (O_even(target_k - target_n) - O_even(-target_n)) - H_num(target_k + target_n))
            dS_ex = sum(
                (F_term(j, target_n) * (-2 * (O_even(j - target_n) - O_even(-target_n)) - H_num(j + target_n))
                 for j in range(target_k)),
                Fraction(0),
            )
            assert vA[0][0] == dS_ex and vA[1][0] == dF_ex and vA[2][0] == S_ex and vA[3][0] == F_ex
            # Certify the exact Erratum discrepancy for paper's O_{-m} = -O_m when n >= 1, k >= n:
            if target_n >= 1 and target_k >= target_n:
                dF_paper = F_ex * (-2 * (O_odd_paper(target_k - target_n) - O_odd_paper(-target_n)) - H_num(target_k + target_n))
                assert dF_ex - dF_paper == 4 * O_even(target_n) * F_ex
            path_checks += 1

    # Higher-order 2-jet lift verification on concrete (k, n):
    # Compute 2nd derivative w.r.t. n using exact rational rules:
    # if f' = f * L, then f'' = f * (L^2 + L')
    def d2M_k_dn2(k: int, n: int) -> List[List[Fraction]]:
        rk = r_k_fn(k, n)
        L = Fraction(-2, 2 * k - 2 * n + 1) - Fraction(1, k + n + 1)
        dL = Fraction(-4, (2 * k - 2 * n + 1) ** 2) + Fraction(1, (k + n + 1) ** 2)
        d2rk = rk * (L * L + dL)
        return [[Fraction(0), Fraction(0)], [Fraction(0), d2rk]]

    def d2M_n_dn2(k: int, n: int) -> List[List[Fraction]]:
        rn = r_n_fn(k, n)
        Ln = Fraction(2, 2 * n + 1) - Fraction(1, k + n + 1) + Fraction(2, 2 * k - 2 * n - 1)
        dLn = Fraction(-4, (2 * n + 1) ** 2) + Fraction(1, (k + n + 1) ** 2) + Fraction(4, (2 * k - 2 * n - 1) ** 2)
        d2rn = rn * (Ln * Ln + dLn)
        R = R_cert(k, n)
        LR = Fraction(-2, 2 * n + 1) + Fraction(2, 2 * k - 2 * n - 1)
        dLR = Fraction(4, (2 * n + 1) ** 2) + Fraction(4, (2 * k - 2 * n - 1) ** 2)
        d2R = R * (LR * LR + dLR)
        d2cn = Fraction(16, (2 * n + 1) ** 3)
        return [[d2cn, d2R], [Fraction(0), d2rn]]

    def jet2_lift(A, B, C):
        # 6x6 Toeplitz block matrix [[A, B, C/2], [0, A, B], [0, 0, A]]
        z = Fraction(0)
        C2 = [[C[i][j] / 2 for j in range(2)] for i in range(2)]
        rows = []
        for i in range(2):
            rows.append([A[i][0], A[i][1], B[i][0], B[i][1], C2[i][0], C2[i][1]])
        for i in range(2):
            rows.append([z, z, A[i][0], A[i][1], B[i][0], B[i][1]])
        for i in range(2):
            rows.append([z, z, z, z, A[i][0], A[i][1]])
        return rows

    jet2_checks = 0
    for n in range(0, 6):
        for k in range(0, 8):
            J_k_np1 = jet2_lift(M_k(k, n + 1), dM_k_dn(k, n + 1), d2M_k_dn2(k, n + 1))
            J_n_k = jet2_lift(M_n(k, n), dM_n_dn(k, n), d2M_n_dn2(k, n))
            J_n_kp1 = jet2_lift(M_n(k + 1, n), dM_n_dn(k + 1, n), d2M_n_dn2(k + 1, n))
            J_k_n = jet2_lift(M_k(k, n), dM_k_dn(k, n), d2M_k_dn2(k, n))
            assert mat_mul(J_k_np1, J_n_k) == mat_mul(J_n_kp1, J_k_n)
            jet2_checks += 1

    return {
        "wz_checks": wz_checks,
        "rank2_cmf_checks": cmf2_checks,
        "rank4_cmf_checks": cmf4_checks,
        "rank4_path_harmonic_checks": path_checks,
        "rank6_jet2_cmf_checks": jet2_checks,
        "pass": True,
    }


# ---------------------------------------------------------------------------
# 3. Exact Rational Pade Approximants, Table 1/2 Audit & Hankel Determinants
# ---------------------------------------------------------------------------

def pi_bounds_machin(scale_digits: int = 35) -> Tuple[Fraction, Fraction]:
    """
    Exact rational lower and upper bounds for pi using Machin's alternating formula:
      pi / 4 = 4 * arctan(1/5) - arctan(1/239).
    Pure integer/Fraction arithmetic (zero floats).
    """
    def arctan_bounds(inv_x: int, terms: int) -> Tuple[Fraction, Fraction]:
        s = Fraction(0)
        p = Fraction(1, inv_x)
        inv_x2 = inv_x * inv_x
        for k in range(terms):
            t = p / (2 * k + 1)
            if k % 2 == 0:
                s += t
            else:
                s -= t
            p /= inv_x2
        nxt = p / (2 * terms + 1)
        # If terms is even, next term is positive -> s < arctan < s + nxt
        if terms % 2 == 0:
            return s, s + nxt
        return s - nxt, s

    lo5, hi5 = arctan_bounds(5, 30)
    lo239, hi239 = arctan_bounds(239, 10)
    pi_lo = 4 * (4 * lo5 - hi239)
    pi_hi = 4 * (4 * hi5 - lo239)
    assert pi_lo < pi_hi
    assert (pi_hi - pi_lo) < Fraction(1, 10 ** 30)
    return pi_lo, pi_hi


def pade_diag_exact(coeffs: List[Fraction], M: int) -> Tuple[Fraction, Fraction, Fraction]:
    """
    Exact diagonal [M/M] Pade approximant at z = 1 from coeffs[0..2M].
    Returns (value_at_1, hankel_det, q_lcm_odd_part).
    """
    # Solve sum_{j=1}^M q_j * c_{ell - j} = -c_ell for ell = M+1 .. 2M
    A = [[coeffs[ell - j] for j in range(1, M + 1)] for ell in range(M + 1, 2 * M + 1)]
    b = [-coeffs[ell] for ell in range(M + 1, 2 * M + 1)]
    q_tail, hdet = solve_linear_exact(A, b)
    q = [Fraction(1)] + q_tail
    p = [
        sum((q[j] * coeffs[k - j] for j in range(k + 1)), Fraction(0))
        for k in range(M + 1)
    ]
    P1 = sum(p, Fraction(0))
    Q1 = sum(q, Fraction(0))
    assert Q1 != 0
    val = P1 / Q1
    # Common denominator of q_j's odd part
    lcm_odd = 1
    for qj in q:
        op = odd_part(qj.denominator)
        lcm_odd = math.lcm(lcm_odd, op)
    return val, hdet, Fraction(lcm_odd, 1)


def check_pade_and_stahl_rate() -> Dict[str, object]:
    """
    Exact rational Pade verification:
      (a) Verifies Section 5.1 explicitly: c0=1, c1=-5/8, c2=243/512,
          b1=243/320, a1=43/320, [1/1]_{f0}(1) = 363/563 (odd denom factor 5).
      (b) Computes exact [M/M]_{f_n}(1) for n in {0,1,2,3}, M = 1..6,
          verifying exact agreement with Table 1 & Table 2 errors against
          Machin rational pi bounds (zero floats!).
      (c) Records exact Hankel determinants & reduced denominator bit-lengths.
      (d) Verifies Stahl capacity rate Pell-unit identities:
          17^2 - 2*12^2 = 1, 1/34 < rho < 1/33, and norm conservation P_M^2 - 2*Q_M^2 = 1.
    """
    # Section 5.1 exact check
    c0, c1, c2 = F_term(0, 0), F_term(1, 0), F_term(2, 0)
    assert (c0, c1, c2) == (Fraction(1), Fraction(-5, 8), Fraction(243, 512))
    v11, hdet11, lcm11 = pade_diag_exact([c0, c1, c2], 1)
    assert v11 == Fraction(363, 563)
    assert hdet11 == Fraction(-5, 8)
    assert lcm11 == Fraction(5, 1)  # odd denominator factor 5 at M=1

    pi_lo, pi_hi = pi_bounds_machin()

    # Reference errors from Table 1 & Table 2 (checked as exact rational intervals!)
    # Format: (n, M) -> (mantissa_lo, mantissa_hi, exp10)
    table_refs = {
        (0, 1): (Fraction(8140, 1000), Fraction(8141, 1000), -3),
        (0, 2): (Fraction(222, 100),   Fraction(224, 100),   -4),
        (0, 3): (Fraction(6218, 1000), Fraction(6219, 1000), -6),
        (0, 4): (Fraction(174, 100),   Fraction(176, 100),   -7),
        (0, 5): (Fraction(4915, 1000), Fraction(4916, 1000), -9),
        (0, 6): (Fraction(137, 100),   Fraction(139, 100),   -10),
        (1, 1): (Fraction(5859, 1000), Fraction(5860, 1000), -3),
        (1, 2): (Fraction(152, 100),   Fraction(154, 100),   -4),
        (1, 3): (Fraction(4256, 1000), Fraction(4257, 1000), -6),
        (1, 4): (Fraction(120, 100),   Fraction(122, 100),   -7),
        (1, 5): (Fraction(3477, 1000), Fraction(3478, 1000), -9),
        (1, 6): (Fraction(100, 100),   Fraction(102, 100),   -10),
        (2, 1): (Fraction(8955, 1000), Fraction(8956, 1000), -3),
        (2, 2): (Fraction(856, 100),   Fraction(858, 100),   -5),
        (2, 4): (Fraction(361, 100),   Fraction(363, 100),   -8),
        (2, 6): (Fraction(232, 100),   Fraction(234, 100),   -11),
        (3, 1): (Fraction(1414, 1000), Fraction(1415, 1000), -2),
        (3, 2): (Fraction(135, 100),   Fraction(137, 100),   -4),
        (3, 4): (Fraction(129, 100),   Fraction(131, 100),   -8),
        (3, 6): (Fraction(523, 100),   Fraction(525, 100),   -12),
    }

    n0_denoms: List[int] = []
    n0_q_odd_bits: List[int] = []
    table_checks = 0
    for n in range(4):
        coeffs = [F_term(k, n) for k in range(13)]
        # Exact target S_n = 2 / ((1/2)_n * pi) bounded in [S_lo, S_hi]
        scale = Fraction(2, 1) / poch(Fraction(1, 2), n)
        S_lo = scale / pi_hi
        S_hi = scale / pi_lo
        for M in range(1, 7):
            val, hdet, q_odd = pade_diag_exact(coeffs, M)
            assert hdet != 0
            if n == 0:
                n0_denoms.append(val.denominator)
                n0_q_odd_bits.append(int(q_odd.numerator).bit_length())
            if (n, M) in table_refs:
                m_lo, m_hi, exp10 = table_refs[(n, M)]
                err_lo = max(Fraction(0), val - S_hi, S_lo - val)
                err_hi = max(abs(val - S_lo), abs(val - S_hi))
                ten_pow = Fraction(1, 10 ** (-exp10))
                assert err_lo > m_lo * ten_pow and err_hi < m_hi * ten_pow, (
                    f"Table mismatch at n={n}, M={M}"
                )
                table_checks += 1

    # Pell-unit Stahl capacity rate rho = (sqrt(2)-1)^4 = 17 - 12*sqrt(2)
    P, Q = 1, 0
    for M in range(1, 13):
        P, Q = 17 * P + 24 * Q, 12 * P + 17 * Q
        assert P * P - 2 * Q * Q == 1
    # Exact bracket 1/34 < 17 - 12*sqrt(2) < 1/33
    assert (34 * 17 - 1) ** 2 > 2 * (34 * 12) ** 2  # 577^2 = 332929 > 332928
    assert (33 * 17 - 1) ** 2 < 2 * (33 * 12) ** 2  # 560^2 = 313600 < 313632

    return {
        "pade_m1_exact": f"{v11.numerator}/{v11.denominator}",
        "table_entries_verified": table_checks,
        "n0_reduced_denom_bits_M1_to_M6": [d.bit_length() for d in n0_denoms],
        "n0_q_odd_lcm_bits_M1_to_M6": n0_q_odd_bits,
        "stahl_pell_powers_verified": 12,
        "pass": True,
    }


def main() -> None:
    t0 = time.perf_counter()

    r1 = check_dyadic_integrality_theorem()
    r2 = check_cmf_and_harmonic_deformations()
    r3 = check_pade_and_stahl_rate()

    payload = {
        "target": "arXiv:2612.02537",
        "title": "Parametric CMFs and Pade Acceleration for Shifted Bauer-Ramanujan Series (Adegoke & Mueller)",
        "slug": "shifted_bauer_ramanujan_cmf_dyadic_rigidity",
        "checks": {
            "dyadic_integrality_theorem": r1,
            "cmf_and_harmonic_deformations": r2,
            "pade_and_stahl_rate": r3,
        },
        "overall": "ALL PASS",
    }

    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    cert_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "certificates",
    )
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "shifted_bauer_ramanujan_cmf_dyadic_rigidity_cert.json")
    cert_doc = {
        "sha256": digest,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cert_doc, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"DYADIC_INTEGRALITY: pairs={r1['pairs_verified']} sl={r1['super_legendre_checks']} n0_kummer={r1['n0_kummer_exact_checks']} threshold_n={r1['sharp_odd_threshold_n']}")
    print(f"CMF_AND_HARMONIC: wz={r2['wz_checks']} rk2={r2['rank2_cmf_checks']} rk4={r2['rank4_cmf_checks']} paths={r2['rank4_path_harmonic_checks']} jet2={r2['rank6_jet2_cmf_checks']}")
    print(f"PADE_AND_STAHL: m1={r3['pade_m1_exact']} table={r3['table_entries_verified']} denom_bits={r3['n0_reduced_denom_bits_M1_to_M6']} odd_lcm_bits={r3['n0_q_odd_lcm_bits_M1_to_M6']}")
    print(f"SHA256: {digest}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
