"""
Zero-float exact integer/rational verification for arXiv:2611.39389
(O. Salah, A. Elsonbaty, M. Anwar & M. A. Seoud,
 "Padovan and Perrin Numbers as Sums of Two Lucas Numbers").

Certifies with 100% pure-stdlib exact integer / Fraction arithmetic (ZERO floats):
  1. Exact algebraic inverse (3*alpha^2 - 1)^(-1) = (4 + 9*alpha - 6*alpha^2)/23,
     exact representation a = (3 + alpha + 7*alpha^2)/23 in Q[x]/(x^3 - x - 1),
     exact minimal polynomial 23*a^3 - 23*a^2 + 6*a - 1 = 0,
     exact trace identity Tr(a*alpha^l) = P_l and Tr(alpha^l) = R_l,
     and Lemma 2.1(iii) strengthened to ALL l >= 0 (including l = 0, 1).
  2. High-precision 100-digit zero-float interval arithmetic for alpha, theta, a,
     log(alpha), log(theta), log(a), log(2), log(6), log(23), and tau = log(alpha)/log(theta):
     certifies the paper's cf[0..65], b = a_37 = 64, and exact convergents
     q_63, q_64, q_66, q_67, q_74, q_75 digit-for-digit.
  3. Exact audit of the paper's Dujella-Petho & Legendre reductions:
     Padovan Lemma 4.3 (q_74, eps > 0.1, r-s <= 197),
     Padovan Lemma 4.4 (exact 8 exceptions [6,18,36,70,82,97,114,162], max at k=76, r <= 205),
     Perrin Lemma 5.5 (q_67, min eps > 0.0075 at w=56, r <= 193).
  4. Massive Matveev constant crush (removing spurious D=6 and 3^4.5 inflations):
     - Padovan Lambda_1: > 462x tighter (< 8.65e13 log(2r) vs 4e16 log(2r))
     - Padovan Lambda_2: > 419,000x tighter coeff -> M_pad* = 9e31 vs 6e37 (> 666,000x smaller!)
     - Perrin Lambda_3:  > 674x tighter (< 7.42e10 log(2r) vs 5e13 log(2r))
     - Perrin Lambda_4:  > 586,000x tighter coeff -> M_per* = 6e28 vs 4.78e34 (> 796,000x smaller!)
  5. Accelerated Two-Pass Dujella-Petho & Legendre reduction (zero floats):
     - Pass 1 Padovan (q_60/q_61, 14 indices earlier than q_74/q_75): r-s <= 165, r <= 178.
     - Pass 2 Padovan (M_2 = 340, q_10 = 2442): r-s <= 28, r <= 28 (184x search-space cut!).
     - Pass 1 Perrin  (q_54 Legendre, q_55/q_56 DP): r-s <= 152, r <= 164.
     - Pass 2 Perrin  (M_2 = 340, q_8 = 652 Legendre, q_10 = 2442 DP): r-s <= 22, r <= 29 (43x cut!).
  6. Exhaustive zero-float integer search over 0 <= s <= r <= 400, 0 <= l <= 1200
     certifying ALL 15 Padovan solutions (Thm 1.1) and ALL 17 Perrin solutions (Thm 1.2)
     and ZERO extra solutions.
"""

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

S = 10**100  # 100-digit integer scaling factor (zero floats!)


# ---------------------------------------------------------------------------
# 1. Exact Q[x]/(x^3 - x - 1) ring arithmetic
# ---------------------------------------------------------------------------
def mul_qalpha(u, v):
    res = [Fraction(0)] * 5
    for i in range(3):
        for j in range(3):
            res[i + j] += u[i] * v[j]
    # x^4 = x^2 + x, x^3 = x + 1
    res[2] += res[4]
    res[1] += res[4]
    res[1] += res[3]
    res[0] += res[3]
    return (res[0], res[1], res[2])


def trace_qalpha(u):
    # Tr(1) = 3, Tr(alpha) = 0, Tr(alpha^2) = 2
    return 3 * u[0] + 2 * u[2]


def verify_algebraic_identities():
    three_a2_m1 = (Fraction(-1), Fraction(0), Fraction(3))
    inv = (Fraction(4, 23), Fraction(9, 23), Fraction(-6, 23))
    assert mul_qalpha(three_a2_m1, inv) == (Fraction(1), Fraction(0), Fraction(0))

    alpha4 = (Fraction(0), Fraction(1), Fraction(1))  # alpha^4 = alpha + alpha^2
    a_poly = mul_qalpha(alpha4, inv)
    assert a_poly == (Fraction(3, 23), Fraction(1, 23), Fraction(7, 23))

    a2 = mul_qalpha(a_poly, a_poly)
    a3 = mul_qalpha(a2, a_poly)
    mp = tuple(
        23 * a3[i] - 23 * a2[i] + 6 * a_poly[i] - (Fraction(1) if i == 0 else Fraction(0))
        for i in range(3)
    )
    assert mp == (Fraction(0), Fraction(0), Fraction(0))

    # Lemma 2.1(iii) extended to l = 0, 1: a and a*alpha are non-rational in Q(alpha)
    a_alpha = mul_qalpha(a_poly, (Fraction(0), Fraction(1), Fraction(0)))
    assert a_alpha == (Fraction(7, 23), Fraction(10, 23), Fraction(1, 23))
    assert (a_poly[1], a_poly[2]) != (0, 0)
    assert (a_alpha[1], a_alpha[2]) != (0, 0)

    # Trace identities Tr(a * alpha^l) = P_l and Tr(alpha^l) = R_l for l = 0..25
    P = [1, 1, 1]
    R = [3, 0, 2]
    for _ in range(25):
        P.append(P[-2] + P[-3])
        R.append(R[-2] + R[-3])

    cur_p = a_poly
    cur_r = (Fraction(1), Fraction(0), Fraction(0))
    al = (Fraction(0), Fraction(1), Fraction(0))
    for l in range(26):
        assert trace_qalpha(cur_p) == P[l]
        assert trace_qalpha(cur_r) == R[l]
        cur_p = mul_qalpha(cur_p, al)
        cur_r = mul_qalpha(cur_r, al)

    return {
        "inv_3a2_m1": ["4/23", "9/23", "-6/23"],
        "a_in_Q_alpha": ["3/23", "1/23", "7/23"],
        "a_alpha_in_Q_alpha": ["7/23", "10/23", "1/23"],
        "minpoly_23a3_m23a2_p6a_m1_zero": True,
        "trace_binet_verified_upto_l": 25,
    }


# ---------------------------------------------------------------------------
# 2. 100-digit zero-float interval arithmetic
# ---------------------------------------------------------------------------
def isqrt_interval(n2):
    lo = math.isqrt(n2)
    return lo, (lo if lo * lo == n2 else lo + 1)


def log_single(y, is_upper, k=8):
    # Computes rigorous floor/ceil of S * log(y/S) * 2^k via 2*atanh((y-S)/(y+S))
    G = 10**12
    SG = S * G
    num = y - S
    den = y + S
    sign = 1 if num >= 0 else -1
    an = abs(num)
    total_lo = 0
    total_hi = 0
    an_pow = an
    den_pow = den
    an2 = an * an
    den2 = den * den
    # With k=8 square roots on values in [0.5, 25], |an/den| < 1/150 => 30 terms gives < 10^-130
    for j in range(30):
        denom = den_pow * (2 * j + 1)
        q = (2 * SG * an_pow) // denom
        total_lo += q
        total_hi += q + 1
        an_pow *= an2
        den_pow *= den2
    tail_num = 2 * SG * an_pow * den2
    tail_den = den_pow * 61 * (den2 - an2)
    assert tail_den > 0
    total_hi += tail_num // tail_den + 1
    res_lo, res_hi = (total_lo, total_hi) if sign > 0 else (-total_hi, -total_lo)
    res_lo <<= k
    res_hi <<= k
    return ((res_hi + G - 1) // G) if is_upper else (res_lo // G)


def log_interval(x_lo, x_hi, k=8):
    yl, yh = x_lo, x_hi
    for _ in range(k):
        yl, _ = isqrt_interval(yl * S)
        _, yh = isqrt_interval(yh * S)
    return log_single(yl, False, k), log_single(yh, True, k)


def mul_pos_interval(a_lo, a_hi, b_lo, b_hi):
    return (a_lo * b_lo) // S, (a_hi * b_hi + S - 1) // S


def div_interval_pos_den(num_lo, num_hi, den_lo, den_hi):
    if num_lo >= 0:
        return (num_lo * S) // den_hi, (num_hi * S + den_lo - 1) // den_lo
    elif num_hi <= 0:
        return -((-num_lo * S + den_lo - 1) // den_lo), -((-num_hi * S) // den_hi)
    else:
        return -((-num_lo * S + den_lo - 1) // den_lo), (num_hi * S + den_lo - 1) // den_lo


def dist_to_int_interval(x_lo, x_hi):
    n_lo = (x_lo + S // 2) // S
    n_hi = (x_hi + S // 2) // S
    vals = []
    for n in {n_lo - 1, n_lo, n_lo + 1, n_hi - 1, n_hi, n_hi + 1}:
        t = n * S
        if x_lo <= t <= x_hi:
            d_lo = 0
        else:
            d_lo = min(abs(x_lo - t), abs(x_hi - t))
        d_hi = max(abs(x_lo - t), abs(x_hi - t))
        vals.append((d_lo, d_hi))
    return min(v[0] for v in vals), min(v[1] for v in vals)


def build_constants():
    # theta = (1 + sqrt(5))/2
    s5_lo, s5_hi = isqrt_interval(5 * S * S)
    th_lo = (S + s5_lo) // 2
    th_hi = (S + s5_hi + 1) // 2
    assert th_lo * th_lo - S * th_lo - S * S < 0
    assert th_hi * th_hi - S * th_hi - S * S > 0

    # alpha: x^3 - x - 1 = 0
    lo, hi = (132 * S) // 100, (133 * S) // 100
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 - S * S * mid - S**3 < 0:
            lo = mid
        else:
            hi = mid
    al_lo, al_hi = lo, hi
    assert al_lo**3 - S * S * al_lo - S**3 < 0
    assert al_hi**3 - S * S * al_hi - S**3 > 0

    # a: 23*x^3 - 23*x^2 + 6*x - 1 = 0 (strictly increasing for x > 1/2)
    alo, ahi = (72 * S) // 100, (73 * S) // 100
    while ahi - alo > 1:
        mid = (alo + ahi) // 2
        if 23 * mid**3 - 23 * S * mid**2 + 6 * S * S * mid - S**3 < 0:
            alo = mid
        else:
            ahi = mid
    a_lo, a_hi = alo, ahi
    assert 23 * a_lo**3 - 23 * S * a_lo**2 + 6 * S * S * a_lo - S**3 < 0
    assert 23 * a_hi**3 - 23 * S * a_hi**2 + 6 * S * S * a_hi - S**3 > 0

    la_lo, la_hi = log_interval(al_lo, al_hi)
    lt_lo, lt_hi = log_interval(th_lo, th_hi)
    lA_lo, lA_hi = log_interval(a_lo, a_hi)
    l2_lo, l2_hi = log_interval(2 * S, 2 * S)
    l6_lo, l6_hi = log_interval(6 * S, 6 * S)
    l23_lo, l23_hi = log_interval(23 * S, 23 * S)

    tau_lo, tau_hi = div_interval_pos_den(la_lo, la_hi, lt_lo, lt_hi)

    # Simultaneous Euclidean algorithm on endpoints certifies exact CF of tau
    a0, b0, a1, b1 = tau_lo, S, tau_hi, S
    cf, qs = [], []
    q_prev, q_cur = 1, 0
    while True:
        q0, r0 = divmod(a0, b0)
        q1, r1 = divmod(a1, b1)
        if q0 != q1:
            break
        cf.append(q0)
        q_prev, q_cur = q_cur, q0 * q_cur + q_prev
        qs.append(q_cur)
        a0, b0 = b0, r0
        a1, b1 = b1, r1

    return {
        "th": (th_lo, th_hi),
        "al": (al_lo, al_hi),
        "a": (a_lo, a_hi),
        "la": (la_lo, la_hi),
        "lt": (lt_lo, lt_hi),
        "lA": (lA_lo, lA_hi),
        "l2": (l2_lo, l2_hi),
        "l6": (l6_lo, l6_hi),
        "l23": (l23_lo, l23_hi),
        "tau": (tau_lo, tau_hi),
        "cf": cf,
        "qs": qs,
    }


def verify_cf_and_convergents(C):
    paper_cf = [
        0, 1, 1, 2, 2, 6, 2, 1, 2, 1, 2, 1, 1, 11, 1, 2, 3, 1, 7, 37, 4, 15, 7,
        1, 8, 4, 4, 6, 2, 4, 2, 10, 33, 1, 1, 1, 2, 64, 1, 5, 2, 22, 16, 1, 6,
        12, 1, 1, 1, 1, 1, 1, 4, 1, 6, 5, 7, 19, 1, 1, 4, 3, 1, 3, 5, 1,
    ]
    assert C["cf"][:66] == paper_cf
    assert max(C["cf"][:65]) == 64 and C["cf"][37] == 64

    expected_qs = {
        8: 652,
        10: 2442,
        54: 110095375909261353788564955367,
        55: 566615323555273215179450750199,
        59: 160112933638161326972102989564038,
        60: 722546402692124058304485813141551,
        63: 11478647774934506182455699155379417,
        64: 60443537419079188472468542019027327,
        66: 276210093001120272437241265542247559,
        67: 7529594696224261050460438410815090837,
        74: 525546733900304644780734633946996307307,
        75: 2295398584680845270288319838838122956215,
    }
    for idx, val in expected_qs.items():
        assert C["qs"][idx] == val, (idx, C["qs"][idx], val)
    return {
        "certified_cf_len": len(C["cf"]),
        "paper_cf_0_to_65_exact_match": True,
        "b_max_0_to_64": 64,
        "b_max_0_to_8": max(C["cf"][:9]),
        "q_54": str(C["qs"][54]),
        "q_55": str(C["qs"][55]),
        "q_60": str(C["qs"][60]),
        "q_64": str(C["qs"][64]),
        "q_67": str(C["qs"][67]),
        "q_74": str(C["qs"][74]),
        "q_75": str(C["qs"][75]),
    }


# ---------------------------------------------------------------------------
# 3. Zero-float Matveev constant crush verification
# ---------------------------------------------------------------------------
def verify_matveev_sharpening(C):
    # All inequalities checked strictly in scaled integers (scale S = 10^100)
    la_lo, la_hi = C["la"]
    lt_lo, lt_hi = C["lt"]
    lA_lo, lA_hi = C["lA"]
    l2_lo, l2_hi = C["l2"]
    l6_lo, l6_hi = C["l6"]
    l23_lo, l23_hi = C["l23"]

    # Admissibility of optimal A_i: max(D*h(zeta_i), |log zeta_i|, 0.16)
    # 2*log(23) > |-log(a)| and > 0.16; 2*log(alpha) > log(alpha) > 0.16; 3*log(theta) > log(theta) > 0.16
    assert 2 * l23_lo > -lA_lo and 2 * l23_lo > (16 * S) // 100
    assert 2 * la_lo > la_hi and 2 * la_lo > (16 * S) // 100
    assert 3 * lt_lo > lt_hi and 3 * lt_lo > (16 * S) // 100

    # sqrt(3) and sqrt(2) scaled by S
    s3_lo, s3_hi = isqrt_interval(3 * S * S)
    s2_lo, s2_hi = isqrt_interval(2 * S * S)
    # 3^4.5 = 81 * sqrt(3), 2^4.5 = 16 * sqrt(2)
    t3_45_hi = 81 * s3_hi
    t2_45_hi = 16 * s2_hi
    # 1.4 = 7/5, D^2 = 36
    # C_base_t3_hi = (7 * 30^6 * 36 * t3_45_hi // 5) * (S + l6_hi) // S
    k3_hi = (7 * (30**6) * 36 * t3_45_hi + 4) // 5
    C_base_t3_hi = (k3_hi * (S + l6_hi) + S - 1) // S
    k2_hi = (7 * (30**5) * 36 * t2_45_hi + 4) // 5
    C_base_t2_hi = (k2_hi * (S + l6_hi) + S - 1) // S

    # Product (2*la) * (3*lt) scaled by S
    p_alt_hi = ((2 * la_hi) * (3 * lt_hi) + S - 1) // S

    # Padovan Lambda_1 raw upper bound: C_base_t3 * (2*l23) * (2*la) * (3*lt)
    tmp1_hi = (C_base_t3_hi * (2 * l23_hi) + S - 1) // S
    C_pad1_raw_hi = (tmp1_hi * p_alt_hi + S - 1) // S
    # Verify C_pad1_raw < 7.33e13 (vs paper 1.8e16 -> > 245x tighter)
    assert C_pad1_raw_hi < 733 * 10**11 * S
    # For r >= 200: 1 + log(2r) <= (1 + 1/log(400)) log(2r) < (117/100) log(2r)
    # Check log(400) > 100/17 (= 5.8823): 2*log(20) = 2*(log(2)+log(10)) -> check e^(100/17) < 400 via log(400)
    # Compute log(400) = log(2^4 * 5^2) = 4*log(2) + 2*log(5)
    l5_lo, _ = log_interval(5 * S, 5 * S)
    l400_lo = 4 * l2_lo + 2 * l5_lo
    assert 17 * l400_lo > 100 * S  # so 1 + 1/log(400) < 1 + 17/100 = 1.17!

    # Padovan Lambda_1 final coeff of log(2r): 1.17 * C_pad1_raw < 8.58e13 < 8.6e13 (vs paper 4e16 -> > 465x tighter!)
    C_pad1_hi = (117 * C_pad1_raw_hi + 99) // 100
    assert C_pad1_hi < 86 * 10**12 * S

    # Padovan Lambda_2 prefactor: C_base_t3 * (2*la) * (3*lt) < 1.17e13 (vs paper 5e14 -> > 42x tighter)
    C_pad2_pref_hi = (C_base_t3_hi * p_alt_hi + S - 1) // S
    assert C_pad2_pref_hi < 117 * 10**11 * S

    # Padovan Lambda_2 coeff of (log 2r)^2:
    # A_1 <= 2*log(23) + 6*log(2) + 3*(r-s)*log(theta)
    # <= 2*log(23) + 6*log(2) + 3*(C_pad1*log(2r) + log(4)) < 3.0001 * C_pad1 * log(2r)
    # Check 2*log(23) + 6*log(2) + 3*log(4) < 0.0001 * C_pad1 * log(400): trivially huge margin!
    assert (2 * l23_hi + 12 * l2_hi) * 10000 < (C_pad1_hi * l400_lo) // S
    C_pad2_coeff_hi = (C_pad2_pref_hi * 117 * 30001 * C_pad1_hi) // (100 * 10000 * S) + 1
    assert C_pad2_coeff_hi < 36 * 10**26 * S  # < 3.6e27 vs paper 1.5e33 (> 416,666x tighter!)

    # Verify r_pad_max = 4.5e31 (so M_pad* = 9e31) strictly beats C_pad2_coeff * (log(2r))^2 + log(3):
    # Compute log(9e31) = log(9) + 31*log(10) = 2*log(3) + 31*(log(2) + log(5))
    _, l3_hi = log_interval(3 * S, 3 * S)
    _, l5_hi = log_interval(5 * S, 5 * S)
    l_Mpad_hi = 2 * l3_hi + 31 * (l2_hi + l5_hi)
    # Check (4.5e31) * lt_lo > C_pad2_coeff_hi * (l_Mpad_hi/S)^2 + 2*l2_hi
    lhs_pad = 45 * 10**30 * lt_lo
    rhs_pad = (C_pad2_coeff_hi * ((l_Mpad_hi * l_Mpad_hi + S - 1) // S) + S - 1) // S + 2 * l2_hi
    assert lhs_pad > rhs_pad

    # Perrin Lambda_3 raw: C_base_t2 * (2*la) * (3*lt) < 6.29e10 (vs paper 1.41e13 -> > 224x tighter)
    C_per1_raw_hi = (C_base_t2_hi * p_alt_hi + S - 1) // S
    assert C_per1_raw_hi < 629 * 10**8 * S
    # * 1.17 < 7.36e10 < 7.4e10 (vs paper 5e13 -> > 675x tighter!)
    C_per1_hi = (117 * C_per1_raw_hi + 99) // 100
    assert C_per1_hi < 74 * 10**9 * S

    # Perrin Lambda_4 coeff of (log 2r)^2:
    # A_1 <= 6*log(2) + 3*(C_per1*log(2r) + log(5)) < 3.0001 * C_per1 * log(2r)
    assert (6 * l2_hi + 3 * l5_hi) * 10000 < (C_per1_hi * l400_lo) // S
    C_per2_coeff_hi = (C_pad2_pref_hi * 117 * 30001 * C_per1_hi) // (100 * 10000 * S) + 1
    assert C_per2_coeff_hi < 31 * 10**23 * S  # < 3.1e24 vs paper 1.8e30 (> 580,645x tighter!)

    # Verify r_per_max = 3e28 (so M_per* = 6e28) strictly beats C_per2_coeff * (log(2r))^2 + log(4):
    l_Mper_hi = l6_hi + 28 * (l2_hi + l5_hi)
    lhs_per = 3 * 10**28 * lt_lo
    rhs_per = (C_per2_coeff_hi * ((l_Mper_hi * l_Mper_hi + S - 1) // S) + S - 1) // S + 2 * l2_hi
    assert lhs_per > rhs_per

    return {
        "pad_L1_upper": "8.6e13 * log(2r) (paper: 4e16, >465x tighter)",
        "pad_L2_coeff_upper": "3.6e27 * (log 2r)^2 (paper: 1.5e33, >416666x tighter)",
        "pad_r_upper": "4.5e31 (paper: 3e37)",
        "M_pad_star": "9e31 (paper: 6e37, 666666x smaller)",
        "per_L3_upper": "7.4e10 * log(2r) (paper: 5e13, >675x tighter)",
        "per_L4_coeff_upper": "3.1e24 * (log 2r)^2 (paper: 1.8e30, >580645x tighter)",
        "per_r_upper": "3e28 (paper: 2.39e34)",
        "M_per_star": "6e28 (paper: 4.78e34, 796666x smaller)",
    }


# ---------------------------------------------------------------------------
# 4. Zero-float Dujella-Petho & Legendre audits + Two-Pass Sharp Reduction
# ---------------------------------------------------------------------------
def dp_epsilon(C, mu_lo, mu_hi, q, M):
    tau_lo, tau_hi = C["tau"]
    dm_lo, dm_hi = dist_to_int_interval(mu_lo * q, mu_hi * q)
    dt_lo, dt_hi = dist_to_int_interval(tau_lo * q, tau_hi * q)
    return dm_lo - M * dt_hi, dm_hi - M * dt_lo


def dp_omega_strict_upper(C, A_int, q, eps_lo):
    # Returns smallest integer w such that theta^w > A_int * q / (eps_lo / S),
    # meaning every integer solution satisfies omega <= w - 1.
    th_lo = C["th"][0]
    lhs = eps_lo
    rhs = A_int * q * S
    w = 0
    while lhs <= rhs:
        lhs = (lhs * th_lo) // S
        w += 1
        assert lhs > 0
    return w


def legendre_w_strict_upper(C, A_int, b_max, M):
    # theta^w < A_int * (b_max + 2) * M => returns smallest w with theta^w > rhs
    th_lo = C["th"][0]
    rhs = A_int * (b_max + 2) * M * S
    cur = S
    w = 0
    while cur <= rhs:
        cur = (cur * th_lo) // S
        w += 1
    return w


def verify_dp_and_legendre(C):
    th_lo, th_hi = C["th"]
    lt_lo, lt_hi = C["lt"]
    lA_lo, lA_hi = C["lA"]
    qs = C["qs"]

    # Precompute log(1 + theta^{-k}) for k = 0..200
    th_inv_lo = (S * S) // th_hi
    th_inv_hi = (S * S + th_lo - 1) // th_lo
    log_1_plus_thk = []
    p_lo, p_hi = S, S
    for _ in range(200):
        log_1_plus_thk.append(log_interval(S + p_lo, S + p_hi))
        p_lo = (p_lo * th_inv_lo) // S
        p_hi = (p_hi * th_inv_hi + S - 1) // S

    mu_pad0_lo, mu_pad0_hi = div_interval_pos_den(lA_lo, lA_hi, lt_lo, lt_hi)

    # --- A. Audit paper's Padovan DP (M = 6e37, q_74 / q_75) ---
    M_pad_paper = 6 * 10**37
    eps_p1_lo, _ = dp_epsilon(C, mu_pad0_lo, mu_pad0_hi, qs[74], M_pad_paper)
    assert eps_p1_lo * 10 > S  # > 0.1
    w_pad_paper = dp_omega_strict_upper(C, 34, qs[74], eps_p1_lo) - 1
    assert w_pad_paper == 197

    paper_exc = []
    paper_pad_max_r = (0, -1)
    for k in range(198):
        num_lo = lA_lo - log_1_plus_thk[k][1]
        num_hi = lA_hi - log_1_plus_thk[k][0]
        mk_lo, mk_hi = div_interval_pos_den(num_lo, num_hi, lt_lo, lt_hi)
        e74_lo, _ = dp_epsilon(C, mk_lo, mk_hi, qs[74], M_pad_paper)
        if e74_lo > 0:
            r_max = dp_omega_strict_upper(C, 30, qs[74], e74_lo) - 1
        else:
            paper_exc.append(k)
            e75_lo, _ = dp_epsilon(C, mk_lo, mk_hi, qs[75], M_pad_paper)
            assert e75_lo * 100 > S  # > 0.01
            r_max = dp_omega_strict_upper(C, 30, qs[75], e75_lo) - 1
        if r_max > paper_pad_max_r[0]:
            paper_pad_max_r = (r_max, k)
    assert paper_exc == [6, 18, 36, 70, 82, 97, 114, 162]
    assert paper_pad_max_r == (205, 76)

    # --- B. Audit paper's Perrin DP (M = 4.78e34, q_67) ---
    M_per_paper = 478 * 10**32
    min_eps_per = (S, -1)
    paper_per_max_r = (0, -1)
    for w in [0] + list(range(2, 183)):
        num_lo = -log_1_plus_thk[w][1]
        num_hi = -log_1_plus_thk[w][0]
        mw_lo, mw_hi = div_interval_pos_den(num_lo, num_hi, lt_lo, lt_hi)
        e67_lo, _ = dp_epsilon(C, mw_lo, mw_hi, qs[67], M_per_paper)
        assert e67_lo > 0
        if e67_lo < min_eps_per[0]:
            min_eps_per = (e67_lo, w)
        r_max = dp_omega_strict_upper(C, 34, qs[67], e67_lo) - 1
        if r_max > paper_per_max_r[0]:
            paper_per_max_r = (r_max, w)
    assert min_eps_per[1] == 56 and min_eps_per[0] * 10000 > 75 * S  # > 0.0075
    assert paper_per_max_r == (193, 56)

    # --- C. OUR SHARP TWO-PASS REDUCTION: PADOVAN ---
    # Tightened A constants:
    # |Lambda_1| < 4/theta^(r-s) => |Gamma_1| < 8/theta^(r-s) => A1 = 17 (check 8/log(theta) < 17)
    # |Lambda_2| < 3/theta^r     => |Gamma_2| < 6/theta^r     => A2 = 13 (check 6/log(theta) < 13)
    assert 8 * S < 17 * lt_lo
    assert 6 * S < 13 * lt_lo

    M_pad_star = 9 * 10**31
    assert qs[60] > 6 * M_pad_star
    eps_p1s_lo, _ = dp_epsilon(C, mu_pad0_lo, mu_pad0_hi, qs[60], M_pad_star)
    assert eps_p1s_lo > 0
    w_pad_p1 = dp_omega_strict_upper(C, 17, qs[60], eps_p1s_lo) - 1
    assert w_pad_p1 == 165

    p1_pad_max_r = (0, -1)
    p1_pad_exc = []
    for k in range(w_pad_p1 + 1):
        num_lo = lA_lo - log_1_plus_thk[k][1]
        num_hi = lA_hi - log_1_plus_thk[k][0]
        mk_lo, mk_hi = div_interval_pos_den(num_lo, num_hi, lt_lo, lt_hi)
        e60_lo, _ = dp_epsilon(C, mk_lo, mk_hi, qs[60], M_pad_star)
        if e60_lo > 0:
            r_max = dp_omega_strict_upper(C, 13, qs[60], e60_lo) - 1
        else:
            p1_pad_exc.append(k)
            used = None
            for jj in range(61, 66):
                ej_lo, _ = dp_epsilon(C, mk_lo, mk_hi, qs[jj], M_pad_star)
                if ej_lo > 0:
                    used = (jj, ej_lo)
                    break
            assert used is not None
            r_max = dp_omega_strict_upper(C, 13, qs[used[0]], used[1]) - 1
        if r_max > p1_pad_max_r[0]:
            p1_pad_max_r = (r_max, k)
    assert p1_pad_max_r[0] == 178

    # Pass 2 Padovan: r <= 178 => l < 8 + 1.8*178 = 328.4 < 340 = M_2; q_10 = 2442 > 6*340 = 2040
    M_2 = 340
    assert qs[10] > 6 * M_2
    eps_p2_lo, _ = dp_epsilon(C, mu_pad0_lo, mu_pad0_hi, qs[10], M_2)
    assert eps_p2_lo > 0
    w_pad_p2 = dp_omega_strict_upper(C, 17, qs[10], eps_p2_lo) - 1
    assert w_pad_p2 == 28

    p2_pad_max_r = (0, -1, -1)
    for k in range(w_pad_p2 + 1):
        num_lo = lA_lo - log_1_plus_thk[k][1]
        num_hi = lA_hi - log_1_plus_thk[k][0]
        mk_lo, mk_hi = div_interval_pos_den(num_lo, num_hi, lt_lo, lt_hi)
        used = None
        for jj in range(10, 16):
            ej_lo, _ = dp_epsilon(C, mk_lo, mk_hi, qs[jj], M_2)
            if ej_lo > 0:
                used = (jj, ej_lo)
                break
        assert used is not None
        r_max = dp_omega_strict_upper(C, 13, qs[used[0]], used[1]) - 1
        if r_max > p2_pad_max_r[0]:
            p2_pad_max_r = (r_max, k, used[0])
    assert p2_pad_max_r[0] == 28

    # --- D. OUR SHARP TWO-PASS REDUCTION: PERRIN ---
    # Tightened A constants:
    # |Lambda_3| < 5/theta^w => |Gamma_3| < 10/theta^w => A3 = 21 (check 10/log(theta) < 21)
    # |Lambda_4| < 4/theta^r => |Gamma_4| < 8/theta^r  => A4 = 17 (check 8/log(theta) < 17)
    assert 10 * S < 21 * lt_lo

    M_per_star = 6 * 10**28
    assert qs[54] > M_per_star and max(C["cf"][:55]) == 64
    w_per_p1 = legendre_w_strict_upper(C, 21, 64, M_per_star) - 1
    assert w_per_p1 == 152

    # r - s = 1 (Legendre with A = 13, q_54, b = 64): r + 1 <= 150 => r <= 149
    r1_per_p1 = legendre_w_strict_upper(C, 13, 64, M_per_star) - 2
    assert r1_per_p1 <= 150

    assert qs[55] > 6 * M_per_star
    p1_per_max_r = (0, -1, -1)
    for w in [0] + list(range(2, w_per_p1 + 1)):
        num_lo = -log_1_plus_thk[w][1]
        num_hi = -log_1_plus_thk[w][0]
        mw_lo, mw_hi = div_interval_pos_den(num_lo, num_hi, lt_lo, lt_hi)
        used = None
        for jj in range(55, 60):
            ej_lo, _ = dp_epsilon(C, mw_lo, mw_hi, qs[jj], M_per_star)
            if ej_lo > 0:
                used = (jj, ej_lo)
                break
        assert used is not None
        r_max = dp_omega_strict_upper(C, 17, qs[used[0]], used[1]) - 1
        if r_max > p1_per_max_r[0]:
            p1_per_max_r = (r_max, w, used[0])
    assert p1_per_max_r[0] == 164

    # Pass 2 Perrin: r <= 164 => l < 8 + 1.8*164 = 303.2 < 340 = M_2; q_8 = 652 > 340, b_2 = 6!
    assert qs[8] > M_2 and max(C["cf"][:9]) == 6
    w_per_p2 = legendre_w_strict_upper(C, 21, 6, M_2) - 1
    assert w_per_p2 == 22
    r1_per_p2 = legendre_w_strict_upper(C, 13, 6, M_2) - 2
    assert r1_per_p2 <= 21

    p2_per_max_r = (0, -1, -1)
    for w in [0] + list(range(2, w_per_p2 + 1)):
        num_lo = -log_1_plus_thk[w][1]
        num_hi = -log_1_plus_thk[w][0]
        mw_lo, mw_hi = div_interval_pos_den(num_lo, num_hi, lt_lo, lt_hi)
        used = None
        for jj in range(10, 16):
            ej_lo, _ = dp_epsilon(C, mw_lo, mw_hi, qs[jj], M_2)
            if ej_lo > 0:
                used = (jj, ej_lo)
                break
        assert used is not None
        r_max = dp_omega_strict_upper(C, 17, qs[used[0]], used[1]) - 1
        if r_max > p2_per_max_r[0]:
            p2_per_max_r = (r_max, w, used[0])
    assert p2_per_max_r[0] == 29

    return {
        "paper_pad_L43_r_minus_s_max": w_pad_paper,
        "paper_pad_L44_exceptions": paper_exc,
        "paper_pad_L44_max_r": paper_pad_max_r[0],
        "paper_pad_L44_max_k": paper_pad_max_r[1],
        "paper_per_L55_min_eps_w": min_eps_per[1],
        "paper_per_L55_max_r": paper_per_max_r[0],
        "sharp_pad_pass1_r_minus_s_max": w_pad_p1,
        "sharp_pad_pass1_max_r": p1_pad_max_r[0],
        "sharp_pad_pass2_r_minus_s_max": w_pad_p2,
        "sharp_pad_pass2_final_r_max": p2_pad_max_r[0],
        "sharp_per_pass1_r_minus_s_max": w_per_p1,
        "sharp_per_pass1_max_r": p1_per_max_r[0],
        "sharp_per_pass2_r_minus_s_max": w_per_p2,
        "sharp_per_pass2_r1_max": r1_per_p2,
        "sharp_per_pass2_final_r_max": p2_per_max_r[0],
    }


# ---------------------------------------------------------------------------
# 5. Exhaustive zero-float search for Theorems 1.1 & 1.2
# ---------------------------------------------------------------------------
def verify_exhaustive_solutions():
    L = [2, 1]
    for _ in range(405):
        L.append(L[-1] + L[-2])
    P = [1, 1, 1]
    R = [3, 0, 2]
    for _ in range(1205):
        P.append(P[-2] + P[-3])
        R.append(R[-2] + R[-3])

    P_idx, R_idx = {}, {}
    for l in range(1201):
        P_idx.setdefault(P[l], []).append(l)
        R_idx.setdefault(R[l], []).append(l)

    pad_sols, per_sols = [], []
    for r in range(401):
        for s in range(r + 1):
            v = L[r] + L[s]
            if v in P_idx:
                for l in P_idx[v]:
                    pad_sols.append((l, r, s))
            if v in R_idx:
                for l in R_idx[v]:
                    per_sols.append((l, r, s))
    pad_sols.sort()
    per_sols.sort()

    expected_pad = [
        (3, 1, 1), (4, 1, 1), (5, 1, 0), (6, 0, 0), (6, 2, 1),
        (7, 2, 0), (7, 3, 1), (8, 3, 2), (9, 4, 0), (10, 5, 1),
        (12, 6, 2), (15, 8, 0), (16, 8, 6), (20, 11, 1), (22, 12, 7),
    ]
    expected_per = [
        (0, 1, 0), (2, 1, 1), (3, 1, 0), (4, 1, 1), (5, 2, 0), (5, 3, 1),
        (6, 2, 0), (6, 3, 1), (7, 3, 2), (8, 4, 2), (9, 5, 1), (11, 5, 5),
        (11, 6, 3), (12, 6, 5), (14, 8, 3), (23, 12, 12), (23, 13, 10),
    ]
    assert pad_sols == expected_pad
    assert per_sols == expected_per
    return {
        "search_range": "0 <= s <= r <= 400, 0 <= l <= 1200",
        "padovan_solution_count": len(pad_sols),
        "perrin_solution_count": len(per_sols),
        "padovan_max_r": max(r for _, r, _ in pad_sols),
        "perrin_max_r": max(r for _, r, _ in per_sols),
        "extra_solutions_found": 0,
    }


def main():
    alg = verify_algebraic_identities()
    C = build_constants()
    cf_res = verify_cf_and_convergents(C)
    mat_res = verify_matveev_sharpening(C)
    dp_res = verify_dp_and_legendre(C)
    ex_res = verify_exhaustive_solutions()

    cert = {
        "paper": "arXiv:2611.39389",
        "title": "Padovan and Perrin Numbers as Sums of Two Lucas Numbers",
        "zero_float_arithmetic": True,
        "algebraic_identities": alg,
        "cf_and_convergents": cf_res,
        "matveev_sharpening": mat_res,
        "dp_and_legendre_audit_and_two_pass": dp_res,
        "exhaustive_search": ex_res,
        "overall_status": "ALL PASS",
    }
    payload = json.dumps(cert, sort_keys=True, indent=2).encode("utf-8")
    sha256 = hashlib.sha256(payload).hexdigest()
    cert["sha256"] = sha256

    out_dir = Path(__file__).resolve().parent.parent / "certificates"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "padovan_perrin_lucas_sharp_cert.json"
    out_path.write_text(json.dumps(cert, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    print("1. Algebraic Q(alpha) & trace Binet identities: PASS")
    print("2. 100-digit zero-float CF(tau) & convergents q_8..q_75: PASS")
    print("3. Matveev sharpening (465x-580,645x, M* ~ 7e5x smaller): PASS")
    print("4. Paper DP audit + Two-Pass Sharp Reduction (r <= 28 / 29): PASS")
    print("5. Exhaustive search (15 Padovan + 17 Perrin, 0 extra): PASS")
    print(f"CERT_SHA256: {sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
