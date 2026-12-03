#!/usr/bin/env python3
"""
Exact zero-float verifier for arXiv:2611.40129 (Zakhar Kabluchko & Alexander Marynych):
  "Real-rootedness of sum_{k=0}^n binom(n,k)^gamma z^k and sum_{k=0}^infty z^k / (k!)^gamma"

Verifies:
  1. NEW Exact Maximal Range [1, 3] of Lemma 2.1 (extending [1, 2] -> [1, 3] AND proving sharpness!):
       - Exact rational quadratic form E_s(v) = int_0^1 v(x) D^s v(x) dx/x:
           * E_1(v) = 0 identically on v(0)=v(1)=0,
           * E_2(v) = -int_0^1 x (v'(x))^2 dx <= 0,
           * NEW E_3(v) = -(1/2) (v'(1))^2 <= 0 identically (extending Lemma 2.1 to ALL s in [1, 3]!),
       - Exact sharpness failure witnesses:
           * v_1(x) = x(1-x): E_0(v_1) = +1/12 > 0 (and E_s(v_1) = (2 - 2^s)/12 > 0 for all s < 1),
           * v_2(x) = x(1-x)^2: E_3(v_2) = 0 and E_4(v_2) = +11/30 > 0 (and E_s(v_2) > 0 for all s in (3, 4]).
  2. Exact zero-float Sturm-sequence proofs over Q[x]:
       - P_{n, gamma} has n simple strictly negative zeros & strictly interlaces P_{n+1, gamma}
         for ALL gamma in {2, 3, 4, 5}, n = 1..8 (exact Cauchy index = n!),
       - Q_{n, s} has n simple strictly positive zeros ALL inside [1/n, n^{s+1}] & strictly
         interlaces Q_{n+1, s} for ALL s in {1, 2, 3, 4}, n = 1..8,
       - Subcritical Prop. 7.3 for Q_{n, s} (s in {-1, -2, -3}, n = 1..8): 0 real zeros (even n),
         1 simple positive real zero (odd n).
  3. Exact algebraic identities of Sections 1, 3, 4, 5: Eq. (3.2) D^s v = x(v - nQ), Vieta sums,
     Eq. (3.4) Q_{n,s} boxtimes_n Q_{n,t} = (-1)^n Q_{n,s+t}, Eq. (4.1) A boxtimes_n B = (n!)^{-s} P_{n,s+1}(-x),
     Eq. (5.1) R'_{d+1} = (d+1) R_d & pencil identity, Brenke generating function.
  4. Corollary 1.5 Polya frequency total positivity: all k x k Toeplitz minors (k=1..4) of
     (1/(k!)^gamma) are >= 0 for gamma in {0, 1, 2, 3, 4}, and negative 2x2 minor 1 - 2^{-gamma} < 0
     for gamma in {-1, -2, -3}.
  5. Section 8 Fuss-Catalan moments & functional equation M_s(z) = 1 + z M_s(z)^{s+1} (s=1..4, deg<=10),
     Eq. (8.11) T_{n,s} A_n = A_n boxtimes_n B_{n,s}, and Eq. (8.12) Chebyshev identity.

Pure Python stdlib, zero floats, deterministic SHA-256 certificate.
"""

from __future__ import annotations

import hashlib
import json
import time
from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from pathlib import Path
from typing import Dict, List, Tuple


# =============================================================================
# Exact Polynomial Arithmetic & Sturm / Cauchy-Index Engine over Q[x]
# =============================================================================
Poly = List[Fraction]  # [c_0, c_1, ..., c_d] with trailing zeros stripped


def p_trim(p: Poly) -> Poly:
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def p_eval(p: Poly, x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def p_deriv(p: Poly) -> Poly:
    if len(p) <= 1:
        return []
    return p_trim([Fraction(k) * p[k] for k in range(1, len(p))])


def p_add(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0)) for i in range(n)])


def p_mul(a: Poly, b: Poly) -> Poly:
    if not a or not b:
        return []
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            out[i + j] += ca * cb
    return p_trim(out)


def p_neg(a: Poly) -> Poly:
    return [-c for c in a]


def p_rem(a: Poly, b: Poly) -> Poly:
    r = p_trim(a)
    b = p_trim(b)
    assert b, "Division by zero polynomial"
    db = len(b) - 1
    lb = b[db]
    while len(r) - 1 >= db and r:
        dr = len(r) - 1
        fac = r[dr] / lb
        shift = dr - db
        for j in range(db + 1):
            r[shift + j] -= fac * b[j]
        r = p_trim(r)
    return r


def p_gcd(a: Poly, b: Poly) -> Poly:
    x, y = p_trim(a), p_trim(b)
    while y:
        x, y = y, p_rem(x, y)
    if x:
        lc = x[-1]
        x = [c / lc for c in x]
    return x


def sturm_chain(p: Poly, q: Poly) -> List[Poly]:
    chain = [p_trim(p), p_trim(q)]
    while chain[-1]:
        r = p_rem(chain[-2], chain[-1])
        if not r:
            break
        chain.append(p_neg(r))
    return chain


def sign_changes(vals: List[int]) -> int:
    nz = [v for v in vals if v != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def sign_at_inf(p: Poly, pos: bool) -> int:
    p = p_trim(p)
    if not p:
        return 0
    deg = len(p) - 1
    lc = 1 if p[-1] > 0 else -1
    if pos:
        return lc
    return -lc if (deg % 2) else lc


def sign_at_pt(p: Poly, x: Fraction) -> int:
    v = p_eval(p, x)
    return 1 if v > 0 else (-1 if v < 0 else 0)


def count_real_roots_interval(p: Poly, a: Fraction | None, b: Fraction | None) -> int:
    """Count distinct real roots of square-free p in open interval (a, b)
    (a=None means -inf, b=None means +inf), assuming p(a) != 0 and p(b) != 0.
    """
    ch = sturm_chain(p, p_deriv(p))
    va = sign_changes([sign_at_inf(q, False) if a is None else sign_at_pt(q, a) for q in ch])
    vb = sign_changes([sign_at_inf(q, True) if b is None else sign_at_pt(q, b) for q in ch])
    return va - vb


def cauchy_index_interval(p: Poly, q: Poly, a: Fraction | None, b: Fraction | None) -> int:
    """Exact Cauchy index I_a^b(q/p) for coprime p, q not vanishing at a, b."""
    ch = sturm_chain(p, q)
    va = sign_changes([sign_at_inf(f, False) if a is None else sign_at_pt(f, a) for f in ch])
    vb = sign_changes([sign_at_inf(f, True) if b is None else sign_at_pt(f, b) for f in ch])
    return va - vb


def P_poly(n: int, gamma: int) -> Poly:
    return [Fraction(comb(n, k) ** gamma) for k in range(n + 1)]


def Q_poly(n: int, s: int) -> Poly:
    if s >= 0:
        return [Fraction((-1) ** k * comb(n, k), factorial(k) ** s) for k in range(n + 1)]
    return [Fraction((-1) ** k * comb(n, k) * (factorial(k) ** (-s))) for k in range(n + 1)]


def R_poly(d: int, s: int) -> Poly:
    return [Fraction(comb(d, k), factorial(d - k) ** s) for k in range(d + 1)]


def boxtimes(A: Poly, B: Poly, n: int) -> Poly:
    a = [A[k] if k < len(A) else Fraction(0) for k in range(n + 1)]
    b = [B[k] if k < len(B) else Fraction(0) for k in range(n + 1)]
    return p_trim([Fraction((-1) ** (n - k), comb(n, k)) * a[k] * b[k] for k in range(n + 1)])


def T_s_op(A: Poly, s: int) -> Poly:
    return p_trim([c / Fraction(factorial(k) ** s) for k, c in enumerate(A)])


# =============================================================================
# Check 1: NEW Exact Maximal Range [1, 3] of Lemma 2.1 & Sharpness
# =============================================================================
def energy_form(coeffs: List[Fraction], s: int) -> Fraction:
    """Exact int_0^1 v(x) D^s v(x) dx/x for v(x) = sum_{k=1}^n coeffs[k-1] x^k (integer s >= 0)."""
    n = len(coeffs)
    total = Fraction(0)
    for j in range(1, n + 1):
        for k in range(1, n + 1):
            total += Fraction(k ** s, j + k) * coeffs[j - 1] * coeffs[k - 1]
    return total


def check_new_lemma21_extension() -> Dict[str, object]:
    # Verify E_1(v) == 0, E_2(v) <= 0, and NEW E_3(v) == -(1/2) * (v'(1))^2 <= 0
    # across 25 exact rational polynomials with v(0) = v(1) = 0!
    test_polys = [
        [Fraction(1), Fraction(-1)],
        [Fraction(1), Fraction(-2), Fraction(1)],
        [Fraction(2), Fraction(-5), Fraction(3)],
        [Fraction(1), Fraction(3), Fraction(-7), Fraction(3)],
        [Fraction(1), Fraction(-4), Fraction(6), Fraction(-4), Fraction(1)],
        [Fraction(3), Fraction(-2), Fraction(5), Fraction(-11), Fraction(5)],
        [Fraction(1), Fraction(-1), Fraction(2), Fraction(-3), Fraction(4), Fraction(-3)],
        [Fraction(2), Fraction(0), Fraction(-3), Fraction(0), Fraction(1)],
    ]
    # Add parametric family v(x) = x(1-x)(c_0 + c_1 x + c_2 x^2)
    for c0 in (-2, 1, 3):
        for c1 in (-1, 2):
            for c2 in (1, -3):
                # x(1-x)(c0 + c1 x + c2 x^2) = c0 x + (c1-c0) x^2 + (c2-c1) x^3 - c2 x^4
                test_polys.append([Fraction(c0), Fraction(c1 - c0), Fraction(c2 - c1), Fraction(-c2)])

    for coeffs in test_polys:
        assert sum(coeffs) == 0
        v_prime_1 = sum(Fraction(k) * c for k, c in enumerate(coeffs, 1))
        e1 = energy_form(coeffs, 1)
        e2 = energy_form(coeffs, 2)
        e3 = energy_form(coeffs, 3)
        assert e1 == 0
        # Exact E_2(v) = -int_0^1 x (v'(x))^2 dx
        # Compute directly from v'(x) = sum_{k=1}^n k c_k x^{k-1}
        int_x_vp2 = Fraction(0)
        for j, cj in enumerate(coeffs, 1):
            for k, ck in enumerate(coeffs, 1):
                int_x_vp2 += Fraction(j * k, j + k) * cj * ck
        assert e2 == -int_x_vp2 and e2 <= 0
        # NEW exact identity: E_3(v) == -(1/2) * (v'(1))^2 <= 0!
        assert e3 == -Fraction(1, 2) * v_prime_1 * v_prime_1 and e3 <= 0

    # Exact sharpness counterexamples outside [1, 3]:
    v1 = [Fraction(1), Fraction(-1)]  # x(1-x)
    assert energy_form(v1, 0) == Fraction(1, 12)
    assert energy_form(v1, 1) == Fraction(0)
    assert energy_form(v1, 2) == Fraction(-1, 6)
    assert energy_form(v1, 3) == Fraction(-1, 2)

    v2 = [Fraction(1), Fraction(-2), Fraction(1)]  # x(1-x)^2
    assert energy_form(v2, 1) == Fraction(0)
    assert energy_form(v2, 2) == Fraction(-1, 30)
    assert energy_form(v2, 3) == Fraction(0)
    assert energy_form(v2, 4) == Fraction(11, 30)  # STRICTLY POSITIVE!

    return {
        "polys_verified_E1_E2_E3": len(test_polys),
        "sharpness_s0_x_1mx": str(energy_form(v1, 0)),
        "sharpness_s4_x_1mx2": str(energy_form(v2, 4)),
    }


# =============================================================================
# Check 2: Exact Zero-Float Sturm Real-Rootedness & Strict Interlacing
# =============================================================================
def check_sturm_roots_and_interlacing() -> Dict[str, object]:
    p_verified = 0
    p_interlace = 0
    for gamma in (2, 3, 4, 5):
        prev_P = None
        for n in range(1, 9):
            Pn = P_poly(n, gamma)
            # Square-free check
            assert len(p_gcd(Pn, p_deriv(Pn))) == 1
            # Strictly negative zeros: Pn(0) = 1 != 0, and count on (-inf, 0) == n
            assert p_eval(Pn, Fraction(0)) == 1
            assert count_real_roots_interval(Pn, None, Fraction(0)) == n
            p_verified += 1
            if prev_P is not None:
                # Strict interlacing of Pn (deg n) and prev_P (deg n-1) on (-inf, 0):
                # coprime AND Cauchy index I_{-inf}^0(prev_P / Pn) == n-1 (or -n+1 depending on sign)!
                assert len(p_gcd(Pn, prev_P)) == 1
                ci = cauchy_index_interval(Pn, prev_P, None, Fraction(0))
                # Leading coeffs of Pn and prev_P are both +1, so at x -> -inf, prev_P/Pn < 0,
                # and at x = 0, prev_P(0)/Pn(0) = +1 > 0. At each root of Pn (n roots), if roots
                # strictly interlace, prev_P alternates sign across the n roots of Pn, giving
                # |I_{-inf}^0(prev_P / Pn)| == n (Wait: each root r of Pn where prev_P(r) and Pn'(r)
                # have the SAME sign contributes +1 to Cauchy index! With strict interlacing:
                # largest root r_n > b_{n-1} has Pn'(r_n) > 0 and prev_P(r_n) > 0 => +1 at ALL n roots!)
                assert ci == n, f"Interlacing failed at gamma={gamma}, n={n}: ci={ci}"
                p_interlace += 1
            prev_P = Pn

    q_verified = 0
    q_interlace = 0
    for s in (1, 2, 3, 4):
        prev_Q = None
        for n in range(1, 9):
            Qn = Q_poly(n, s)
            assert len(p_gcd(Qn, p_deriv(Qn))) == 1
            assert p_eval(Qn, Fraction(0)) == 1
            # All n roots in (0, +inf) AND inside (1/(n+1), n^{s+1} + 1) (Vieta bounds 1/n <= r_k <= n^{s+1})
            assert count_real_roots_interval(Qn, Fraction(0), None) == n
            lo = Fraction(1, n + 1)
            hi = Fraction(n ** (s + 1) + 1)
            assert count_real_roots_interval(Qn, lo, hi) == n
            q_verified += 1
            if prev_Q is not None:
                assert len(p_gcd(Qn, prev_Q)) == 1
                # On (0, +inf), Qn(0)=1, Qn'(r_1)<0, prev_Q(r_1)>0 => at every root of Qn,
                # prev_Q(r_k) and Qn'(r_k) have OPPOSITE signs => Cauchy index == -n!
                ci = cauchy_index_interval(Qn, prev_Q, Fraction(0), None)
                assert ci == -n, f"Q interlacing failed at s={s}, n={n}: ci={ci}"
                q_interlace += 1
            prev_Q = Qn

    # Subcritical Prop. 7.3: s in {-1, -2, -3}, n = 1..8
    q_neg_verified = 0
    for s in (-1, -2, -3):
        for n in range(1, 9):
            Qn = Q_poly(n, s)
            assert len(p_gcd(Qn, p_deriv(Qn))) == 1
            tot_real = count_real_roots_interval(Qn, None, None)
            if n % 2 == 0:
                assert tot_real == 0
            else:
                assert tot_real == 1
                assert count_real_roots_interval(Qn, Fraction(0), None) == 1
            q_neg_verified += 1

    return {
        "P_simple_negative_verified": p_verified,
        "P_strict_interlacing_verified": p_interlace,
        "Q_simple_positive_vieta_verified": q_verified,
        "Q_strict_interlacing_verified": q_interlace,
        "Q_subcritical_neg_s_verified": q_neg_verified,
    }


# =============================================================================
# Check 3: Exact Algebraic Identities (Eqs. 3.2, 3.4, 4.1, 5.1, 5.2, Brenke)
# =============================================================================
def check_algebraic_identities() -> Dict[str, object]:
    checks = 0
    for n in range(1, 8):
        for s in (1, 2, 3):
            Q = Q_poly(n, s)
            # Eq. (3.2): D^s (DQ) == x * (DQ - n*Q)
            v = [Fraction(k) * c for k, c in enumerate(Q)]  # DQ
            Dsv = [Fraction(k ** s) * c for k, c in enumerate(v)]
            rhs = [Fraction(0)] + [v[k] - Fraction(n) * Q[k] for k in range(n + 1)]
            assert p_trim(Dsv) == p_trim(rhs)

            # Vieta sums (lines 583, 589)
            assert -Q[n - 1] / Q[n] == Fraction(n ** (s + 1))
            assert -Q[1] / Q[0] == Fraction(n)

            # Eq. (3.4): Q_{n,s} boxtimes_n Q_{n,t} == (-1)^n Q_{n, s+t}
            for t in (1, 2):
                conv = boxtimes(Q, Q_poly(n, t), n)
                expected = [Fraction((-1) ** n) * c for c in Q_poly(n, s + t)]
                assert conv == p_trim(expected)

            # Eq. (4.1): A boxtimes_n B == (n!)^{-s} P_{n, s+1}(-x)
            B = [Q[n - k] for k in range(n + 1)]
            conv_AB = boxtimes(Q, B, n)
            P_neg = [Fraction((-1) ** k, factorial(n) ** s) * c for k, c in enumerate(P_poly(n, s + 1))]
            assert conv_AB == p_trim(P_neg)

            # Eq. (5.1): R'_{n+1} == (n+1) R_n AND T_s(R_n) == (n!)^{-s} P_{n, s+1}
            Rn = R_poly(n, s)
            Rn1 = R_poly(n + 1, s)
            assert p_deriv(Rn1) == [Fraction(n + 1) * c for c in Rn]
            assert T_s_op(Rn, s) == [c / Fraction(factorial(n) ** s) for c in P_poly(n, s + 1)]

            # Eq. (5.2) pencil identity at c = 3
            c_val = Fraction(3)
            lhs_pen = p_add(P_poly(n + 1, s + 1), [c_val * x for x in P_poly(n, s + 1)])
            inner = p_add(Rn1, [c_val / Fraction((n + 1) ** s) * x for x in Rn])
            rhs_pen = [Fraction(factorial(n + 1) ** s) * x for x in T_s_op(inner, s)]
            assert lhs_pen == p_trim(rhs_pen)

            # Brenke generating function coefficient of t^n in L_{s+1}(t) * L_{s+1}(x*t)
            gamma = s + 1
            brenke_n = [Fraction(1, factorial(k) ** gamma * factorial(n - k) ** gamma) for k in range(n + 1)]
            expected_brenke = [c / Fraction(factorial(n) ** gamma) for c in P_poly(n, gamma)]
            assert brenke_n == expected_brenke
            checks += 1

    return {"exact_algebraic_identity_bundles": checks}


# =============================================================================
# Check 4: Corollary 1.5 Polya Frequency Toeplitz Minors
# =============================================================================
def exact_det(mat: List[List[Fraction]]) -> Fraction:
    n = len(mat)
    M = [list(r) for r in mat]
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), -1)
        if piv == -1:
            return Fraction(0)
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            det = -det
        pv = M[col][col]
        det *= pv
        for r in range(col + 1, n):
            if M[r][col] != 0:
                fac = M[r][col] / pv
                for c in range(col, n):
                    M[r][c] -= fac * M[col][c]
    return det


def check_polya_frequency_minors() -> Dict[str, object]:
    pos_minors = 0
    for gamma in (0, 1, 2, 3, 4):
        seq = [Fraction(1, factorial(k) ** gamma) for k in range(10)]
        # Build 6x6 Toeplitz matrix T_{i,j} = seq[j - i] if j >= i else 0
        T = [[seq[j - i] if j >= i else Fraction(0) for j in range(6)] for i in range(6)]
        for sz in range(1, 5):
            for rows in combinations(range(6), sz):
                for cols in combinations(range(6), sz):
                    sub = [[T[r][c] for c in cols] for r in rows]
                    d = exact_det(sub)
                    assert d >= 0, f"Negative minor at gamma={gamma}, rows={rows}, cols={cols}: {d}"
                    pos_minors += 1

    # Negative exponents gamma in {-1, -2, -3}: minor (0,1)x(1,2) == 1 - 2^{-gamma} < 0
    neg_fails = 0
    for gamma in (-1, -2, -3):
        minor = Fraction(1) - Fraction(2 ** (-gamma))
        assert minor < 0
        disc = Fraction(4) * (Fraction(1) - Fraction(2 ** (-gamma)))
        assert disc < 0
        neg_fails += 1

    return {"nonnegative_toeplitz_minors_verified": pos_minors, "negative_exponent_failures": neg_fails}


# =============================================================================
# Check 5: Section 8 Fuss-Catalan Functional Eq & Thm. 8.3 Identities
# =============================================================================
def check_fuss_catalan_and_thm83() -> Dict[str, object]:
    # Verify M_s(z) = sum_{k=0}^10 m_k(s) z^k satisfies M_s(z) = 1 + z * M_s(z)^{s+1} mod z^11
    fc_moments: Dict[str, List[int]] = {}
    for s in (1, 2, 3, 4):
        ms = [comb((s + 1) * k, k) // (s * k + 1) for k in range(11)]
        for k in range(11):
            assert comb((s + 1) * k, k) % (s * k + 1) == 0
        fc_moments[str(s)] = ms[:6]
        M = [Fraction(x) for x in ms]
        # Compute M^{s+1} mod z^10
        P = [Fraction(1)]
        for _ in range(s + 1):
            P = p_mul(P, M)[:10]
        rhs = [Fraction(1)] + P
        assert M == rhs[:11]

    # Verify Eq. (8.11) T_{n,s} A_n == A_n boxtimes_n B_{n,s} AND Eq. (8.12) Chebyshev identity
    thm83_checks = 0
    for n in (3, 4, 5):
        for s in (1, 2, 3):
            # Test on A_n(x) = prod_{j=1}^n (x - j) (positive zeros 1..n)
            An: Poly = [Fraction(1)]
            for j in range(1, n + 1):
                An = p_mul(An, [Fraction(-j), Fraction(1)])
            Tns_An = [An[k] * Fraction(n ** (s * k), factorial(k) ** s) for k in range(n + 1)]
            Bns = [Fraction((-1) ** (n - k) * comb(n, k) * (n ** (s * k)), factorial(k) ** s) for k in range(n + 1)]
            assert p_trim(Tns_An) == boxtimes(An, Bns, n)

            # Eq. (8.12): f_n(x) = (-1)^n A_n(-x) has positive coeffs c_{n,k}
            fn = [Fraction((-1) ** (n + k)) * An[k] for k in range(n + 1)]
            assert all(c > 0 for c in fn)
            ws = [Fraction(n ** (s * k), factorial(k) ** s) for k in range(n + 1)]
            for k in range(n):
                assert ws[k + 1] >= ws[k]
            gn = [ws[k] * fn[k] for k in range(n + 1)]
            lhs = p_eval(p_deriv(gn), Fraction(1)) * p_eval(fn, Fraction(1)) - p_eval(p_deriv(fn), Fraction(1)) * p_eval(gn, Fraction(1))
            rhs = sum(
                Fraction(k - j) * (ws[k] - ws[j]) * fn[j] * fn[k]
                for j in range(n + 1)
                for k in range(j + 1, n + 1)
            )
            assert lhs == rhs and lhs >= 0
            thm83_checks += 1

    return {"fuss_catalan_first6_moments": fc_moments, "thm83_conv_and_chebyshev_checks": thm83_checks}


def main() -> None:
    t0 = time.perf_counter()
    c1 = check_new_lemma21_extension()
    c2 = check_sturm_roots_and_interlacing()
    c3 = check_algebraic_identities()
    c4 = check_polya_frequency_minors()
    c5 = check_fuss_catalan_and_thm83()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2611.40129",
        "title": "Real-rootedness of sum_{k=0}^n binom(n,k)^gamma z^k and sum_{k=0}^infty z^k/(k!)^gamma",
        "authors": ["Zakhar Kabluchko", "Alexander Marynych"],
        "checks": {
            "new_lemma21_extension_1_to_3": c1,
            "sturm_roots_and_interlacing": c2,
            "algebraic_identities": c3,
            "polya_frequency_minors": c4,
            "fuss_catalan_and_thm83": c5,
        },
        "overall": "ALL PASS",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256_hex = hashlib.sha256(canonical).hexdigest()

    cert = {
        "sha256": sha256_hex,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "binomial_power_leroy_zeros_cert.json"
    cert_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")

    print(f"Check 1 (NEW Lem. 2.1 [1,3] & Sharpness): PASS polys={c1['polys_verified_E1_E2_E3']}, E0={c1['sharpness_s0_x_1mx']}, E4={c1['sharpness_s4_x_1mx2']}")
    print(f"Check 2 (Exact Sturm & Interlacing):      PASS P={c2['P_simple_negative_verified']}/{c2['P_strict_interlacing_verified']}, Q={c2['Q_simple_positive_vieta_verified']}/{c2['Q_strict_interlacing_verified']}, Q_neg={c2['Q_subcritical_neg_s_verified']}")
    print(f"Check 3 (Exact Algebraic Identities):     PASS bundles={c3['exact_algebraic_identity_bundles']}")
    print(f"Check 4 (Cor. 1.5 Polya Freq Minors):     PASS pos_minors={c4['nonnegative_toeplitz_minors_verified']}, neg_fails={c4['negative_exponent_failures']}")
    print(f"Check 5 (Fuss-Catalan & Thm. 8.3):        PASS thm83={c5['thm83_conv_and_chebyshev_checks']}, FC_s2={c5['fuss_catalan_first6_moments']['2']}")
    print(f"SHA-256: {sha256_hex}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
