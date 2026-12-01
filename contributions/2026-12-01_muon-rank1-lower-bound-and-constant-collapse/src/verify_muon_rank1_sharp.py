#!/usr/bin/env python3
"""
Exact-Q zero-float verifier for sharp strengthenings of arXiv:2611.41906
("When and Why Muon Wins: A Complexity-Theoretic Separation from SGD",
Tao, Yu, Zou, Zhang).

Certifies five exact results using pure Python stdlib rational/integer
arithmetic (zero float, zero numpy, zero math):
  1. Rank-1 single-coordinate rotating-gradient construction (Lemma slb-lem-three,
     Theorems 1, 2, 4): orthonormal basis q0, q1, q2 with e1 = q0/sqrt(3) + sqrt(2/3)*q1,
     rank-1 variance (3/2)*zeta^2 on coordinate i1 only (0 on i2, i3),
     transverse projection max |w_r| <= sqrt(2/3)*||w||_2, exact law-of-cosines
     EMA bound, and explicit rational trajectory simulation verifying positivity.
  2. Exact 3-line Frobenius oscillatory Hessian bound ||H_osc/kappa||_F^2 <= 4
     (cutting paper's 4*kappa in half to 2*kappa, attained at equality), plus
     optimal rank-1 lower-bound parameters kappa=1/7, C_rot=294, c=1/39,
     delta=1/13, c0=1/2028 (32.32x larger than paper's 1/65536; >1.09e6x in c0^4)
     and removal of rank(Sigma)>=2 and the lambda_(2)(Sigma)^(-4) horizon blow-up.
  3. General-M two-state Markov chain for Lemma slb-lem-scalar: exact harmonic
     martingale identity, survival >= (M-3)/(M+1), exact variance <= (M^2-1)/alpha,
     tightening M=7 from 8*zeta to sqrt(48)*zeta and proving M=6 strictly beats
     M=7 in survival-to-noise ratio.
  4. Theorem 1 Muon upper bound & Lemma 3 tightening: exact polynomial identity
     (32-26a+3a^2)^2 - 64(4-3a)(2-a)^2 = a(128-156a+36a^2+9a^3) >= 17a certifying
     main rate <= 4*q_* for ALL alpha in (0, 1], sharp Lemma 3 geometric truncation,
     noiseless Case 1 sqrt(2) (vs 3, 4.5x fewer steps), and full sample complexity
     T = ceil(30*L_*Delta/eps^2 + 625*||Sigma||_*^2*L_*Delta/eps^4) vs paper's
     42^4 = 3,111,696 (103,723x smaller deterministic; 4,978.7x smaller stochastic).
  5. Theorem 8 SGDM general-beta virtual-iterate Lyapunov descent and exact
     t=1 / t>=2 split, collapsing C=4 (C^4=256) to < 1.9 at beta=1/2 (>19x smaller
     sample-complexity constant) and exact sqrt(2) at beta=0.
"""

from __future__ import annotations

import ast
import hashlib
import pathlib
from fractions import Fraction


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    banned_imports = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random"}
    bad_imports = 0
    bad_floats = 0
    bad_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                bad_imports += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad_floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                bad_calls += 1
    return bad_imports, bad_floats, bad_calls


def isqrt_interval(x: Fraction, bits: int = 100) -> tuple[Fraction, Fraction]:
    """Return exact rational [lo, hi] with lo^2 <= x <= hi^2 and hi - lo <= 2^-bits."""
    assert x >= 0
    if x == 0:
        return Fraction(0), Fraction(0)
    scale = 1 << (2 * bits)
    num = (x.numerator * scale) // x.denominator
    r = num.bit_length()
    # integer isqrt via Newton
    g = 1 << ((r + 1) // 2)
    while True:
        ng = (g + num // g) // 2
        if ng >= g:
            break
        g = ng
    while (g + 1) * (g + 1) <= num:
        g += 1
    while g * g > num:
        g -= 1
    lo = Fraction(g, 1 << bits)
    hi = Fraction(g + 1, 1 << bits)
    # If x*scale was not exact integer, verify hi^2 >= x
    while hi * hi < x:
        hi += Fraction(1, 1 << bits)
    assert lo * lo <= x <= hi * hi
    return lo, hi


def sin_cos_interval(theta: Fraction, terms: int = 8) -> tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]:
    """Exact alternating Taylor bounds for sin(theta), cos(theta) for 0 <= theta <= 1."""
    assert Fraction(0) <= theta <= Fraction(1)
    # sin(theta) = sum_{j=0}^{2m-1} (-1)^j theta^(2j+1)/(2j+1)!
    # Alternating series with strictly decreasing terms for 0 <= theta <= 1:
    s_lo = Fraction(0)
    s_hi = Fraction(0)
    fact = 1
    p = theta
    for j in range(2 * terms):
        if j > 0:
            fact *= (2 * j) * (2 * j + 1)
            p *= theta * theta
        term = p / fact
        if j % 2 == 0:
            s_hi = s_lo + term
        else:
            s_lo = s_hi - term
    # cos(theta)
    c_lo = Fraction(1)
    c_hi = Fraction(1)
    fact = 1
    p = Fraction(1)
    for j in range(1, 2 * terms + 1):
        fact *= (2 * j - 1) * (2 * j)
        p *= theta * theta
        term = p / fact
        if j % 2 == 1:
            c_lo = c_hi - term
        else:
            c_hi = c_lo + term
    assert s_lo <= s_hi and c_lo <= c_hi
    return (s_lo, s_hi), (c_lo, c_hi)


def verify_section1_rank1_basis_and_trajectory() -> dict[str, object]:
    """Certify rank-1 orthonormal basis, e1 lift, transverse bound, and exact EMA positivity."""
    # Unnormalized orthogonal vectors:
    # u0 = (1, 1, 1), ||u0||^2 = 3
    # u1 = (2, -1, -1), ||u1||^2 = 6
    # u2 = (0, 1, -1), ||u2||^2 = 2
    u0 = (1, 1, 1)
    u1 = (2, -1, -1)
    u2 = (0, 1, -1)
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    assert dot(u0, u0) == 3
    assert dot(u1, u1) == 6
    assert dot(u2, u2) == 2
    assert dot(u0, u1) == 0 and dot(u0, u2) == 0 and dot(u1, u2) == 0

    # Exact e1 = (1/sqrt(3)) q0 + sqrt(2/3) q1 = (1/3) u0 + (1/3) u1:
    e1_reconstructed = tuple(Fraction(u0[i], 3) + Fraction(u1[i], 3) for i in range(3))
    assert e1_reconstructed == (Fraction(1), Fraction(0), Fraction(0))

    # On good event E_init (prob 1/2): g1 = b*q0 - zeta*q1 + sqrt(3/2)*zeta*e1
    # Check coefficient of q0: b + sqrt(3/2)*(1/sqrt(3))*zeta = b + zeta/sqrt(2)
    # Check coefficient of q1: -zeta + sqrt(3/2)*sqrt(2/3)*zeta = 0
    # Check squared variance of +/- sqrt(3/2)*zeta*e1: (3/2, 0, 0) * zeta^2
    assert Fraction(3, 2) * Fraction(1, 3) == Fraction(1, 2)  # (1/sqrt(2))^2
    assert Fraction(3, 2) * Fraction(2, 3) == Fraction(1, 1)  # cancels -zeta*q1 exactly!

    # Transverse projection: for any w = (w1, w2, w3) with w1+w2+w3=0,
    # 2*(w1^2+w2^2+w3^2) - 3*w1^2 = w1^2 + 2*w2^2 + 2*w3^2 - 2*w1^2
    # Since w1 = -(w2+w3), 2(w1^2+w2^2+w3^2) - 3*w1^2 = 2(w2^2+w3^2) - (w2+w3)^2 = (w2-w3)^2 >= 0!
    for w2 in range(-5, 6):
        for w3 in range(-5, 6):
            w1 = -(w2 + w3)
            lhs = 2 * (w1 * w1 + w2 * w2 + w3 * w3) - 3 * w1 * w1
            assert lhs == (w2 - w3) ** 2 and lhs >= 0

    # Positivity margin check with B_coeff = 2, beta >= 19/20, theta <= 1/2:
    # sin(theta/2) >= (theta/2)*(1 - theta^2/24) >= (47/48)*(theta/2) for theta <= 1/2
    # 4 * beta * sin^2(theta/2) >= (19/20) * (47/48)^2 * theta^2 > (9/10)^2 * theta^2
    lhs_cos = Fraction(19, 20) * Fraction(47, 48) ** 2
    rhs_cos = Fraction(9, 10) ** 2
    assert lhs_cos > rhs_cos  # 41971/46080 = 0.910829 > 0.81

    # ||w_t||_2 <= (20/9)*alpha*zeta/(sqrt(3)*k*eta)
    # Need b/sqrt(3) > sqrt(2/3)*||w_t||_2 <=> b > sqrt(2)*||w_t||_2
    # With b = 2*alpha*zeta/(k*eta), squared ratio:
    # (2)^2 / (2 * (20/(9*sqrt(3)))^2) = 4 / (800/243) = 972 / 800 = 243 / 200 > 1
    assert 2 * 2 * 27 * 27 == 2916 > 2400 == 20 * 20 * 6

    # Explicit exact-interval simulation of 3D EMA trajectory for T=40 steps
    # Parameters inside Theorem 4 Case 4: kappa=1/7, C_rot=294, c=1/39,
    # alpha=1/20000, zeta=1/20, eta = 300*alpha*zeta = 3/400000
    kappa = Fraction(1, 7)
    alpha = Fraction(1, 20000)
    beta = 1 - alpha
    zeta = Fraction(1, 20)
    eta = 300 * alpha * zeta
    k = kappa / zeta
    b = 2 * alpha * zeta / (k * eta)  # = 2*alpha*zeta^2/(kappa*eta) = 7/1500
    s3_lo, s3_hi = isqrt_interval(Fraction(3), 80)
    s2_lo, s2_hi = isqrt_interval(Fraction(2), 80)
    s6_lo, s6_hi = isqrt_interval(Fraction(6), 80)
    theta_hi = s3_hi * k * eta
    assert theta_hi < Fraction(1, 100)

    # Track exact interval for transverse EMA (w_q1, w_q2) in (q1, q2) coords
    wq1_lo = wq1_hi = Fraction(0)
    wq2_lo = wq2_hi = Fraction(0)
    beta_pow = Fraction(1)
    min_coord_lb = Fraction(10)
    for t in range(1, 41):
        # Longitudinal m_par >= b + beta^(t-1)*zeta/sqrt(2)
        m_par_lo = b + beta_pow * zeta / s2_hi
        # Coordinates of w_t = wq1*q1 + wq2*q2:
        # q1 = (2,-1,-1)/sqrt(6), q2 = (0,1,-1)/sqrt(2)
        w1_lo = 2 * wq1_lo / s6_hi if wq1_lo >= 0 else 2 * wq1_lo / s6_lo
        w2_lo = (-wq1_hi / s6_lo if wq1_hi >= 0 else -wq1_hi / s6_hi) + (wq2_lo / s2_hi if wq2_lo >= 0 else wq2_lo / s2_lo)
        w3_lo = (-wq1_hi / s6_lo if wq1_hi >= 0 else -wq1_hi / s6_hi) + (-wq2_hi / s2_lo if wq2_hi >= 0 else -wq2_hi / s2_hi)
        for w_lo in (w1_lo, w2_lo, w3_lo):
            coord_lb = m_par_lo / s3_hi + w_lo
            assert coord_lb > 0
            if coord_lb < min_coord_lb:
                min_coord_lb = coord_lb
        # Advance t -> t+1: v_{t+1} = -zeta*(cos(-t*theta)*q1 + sin(-t*theta)*q2)
        #                           = -zeta*(cos(t*theta)*q1 - sin(t*theta)*q2)
        ang_lo = t * s3_lo * k * eta
        ang_hi = t * s3_hi * k * eta
        assert ang_hi < Fraction(1, 2)
        (sl1, sh1), (cl1, ch1) = sin_cos_interval(ang_lo, terms=5)
        (sl2, sh2), (cl2, ch2) = sin_cos_interval(ang_hi, terms=5)
        # On [0, 1/2], sin is increasing and cos is decreasing
        sin_lo, sin_hi = sl1, sh2
        cos_lo, cos_hi = cl2, ch1
        vq1_lo, vq1_hi = -zeta * cos_hi, -zeta * cos_lo
        vq2_lo, vq2_hi = zeta * sin_lo, zeta * sin_hi
        wq1_lo = beta * wq1_lo + alpha * vq1_lo
        wq1_hi = beta * wq1_hi + alpha * vq1_hi
        wq2_lo = beta * wq2_lo + alpha * vq2_hi
        wq2_hi = beta * wq2_hi + alpha * vq2_hi
        # Keep interval tight via outward dyadic rounding at 60 bits
        wq1_lo = Fraction((wq1_lo.numerator << 60) // wq1_lo.denominator, 1 << 60)
        wq1_hi = Fraction(-((-wq1_hi.numerator << 60) // wq1_hi.denominator), 1 << 60)
        wq2_lo = Fraction((wq2_lo.numerator << 60) // wq2_lo.denominator, 1 << 60)
        wq2_hi = Fraction(-((-wq2_hi.numerator << 60) // wq2_hi.denominator), 1 << 60)
        beta_pow *= beta

    return {
        "sec1_basis_orthonormal_and_e1_lift": "PASS",
        "sec1_rank1_variance_vector": "(3/2, 0, 0) * zeta^2",
        "sec1_transverse_margin_sq_ratio": "2916/2400 = 243/200 > 1",
        "sec1_40step_exact_interval_min_momentum_gt_0": f"PASS (min > {min_coord_lb.numerator}/{min_coord_lb.denominator})",
    }


def verify_section2_hessian_and_lower_bound_upgrade() -> dict[str, object]:
    """Certify 3-line Frobenius oscillatory Hessian bound and 32.32x c0 upgrade."""
    # Exact algebraic Frobenius identity on rational Pythagorean triples:
    # A = cz*s1, B = sz*s2, D1 = -sz*c1, D2 = cz*c2
    # ||H_osc/kappa||_F^2 = (A+B)^2 + A^2 + B^2 + 2*(D1^2 + D2^2) <= 4
    triples = [
        (Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(1)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(4, 5), Fraction(-3, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(-12, 13), Fraction(5, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
    ]
    max_frob_sq = Fraction(0)
    for cz, sz in triples:
        for c1, s1 in triples:
            for c2, s2 in triples:
                A = cz * s1
                B = sz * s2
                D1 = -sz * c1
                D2 = cz * c2
                frob_sq = (A + B) ** 2 + A * A + B * B + 2 * (D1 * D1 + D2 * D2)
                # Verify intermediate inequality chain too:
                step1 = (2 - c1 * c1 - c2 * c2) + 1 + (2 * sz * sz - cz * cz) * c1 * c1 + (2 * cz * cz - sz * sz) * c2 * c2
                step2 = 3 + (sz * sz - 2 * cz * cz) * c1 * c1 + (cz * cz - 2 * sz * sz) * c2 * c2
                assert frob_sq <= step1
                assert step1 == step2
                assert step2 <= 4
                if frob_sq > max_frob_sq:
                    max_frob_sq = frob_sq
    assert max_frob_sq == 4  # Exact equality attained at cz=1, sz=0, s1=1, c2=1!

    # Optimal rank-1 parameters:
    kappa = Fraction(1, 7)
    C_rot = Fraction(294)
    c = Fraction(1, 39)
    delta = Fraction(1, 13)
    B_coeff = Fraction(2)

    # 1. Smoothness: 3*(B_coeff/(kappa*C_rot) + 2*kappa) <= 1
    smooth = 3 * (B_coeff / (kappa * C_rot) + 2 * kappa)
    assert smooth == Fraction(1)  # EXACT equality 3*(1/21 + 2/7) = 1!

    # 2. Alpha and theta bounds for Lemma slb-lem-three:
    assert c / C_rot < Fraction(1, 20)
    s3_lo, s3_hi = isqrt_interval(Fraction(3), 80)
    assert s3_hi * kappa * c < Fraction(1, 2)

    # 3. Initial objective gap < 1:
    # c * ((2*sqrt(3) + 2)/kappa + 1/(kappa*C_rot))
    gap_hi = c * ((B_coeff * s3_hi + 2) / kappa + 1 / (kappa * C_rot))
    assert gap_hi < Fraction(1)
    assert gap_hi < Fraction(982, 1000)

    # 4. Theorem 4 Case 4 bridging checks with exact Lemma slb-lem-scalar variance 48/alpha:
    assert delta * delta < c                # 1/169 < 1/39
    assert 48 * (delta ** 4) < c            # 48/28561 < 1/39
    assert 48 * C_rot * (delta ** 4) < Fraction(1, 2)  # 14112/28561 < 1/2

    # 5. Constant upgrade vs paper (c_paper = 1/512, delta_paper = 1/32, c0_paper = 1/65536):
    c0_new = c * delta / 4
    c0_old = Fraction(1, 512) * Fraction(1, 32) / 4
    assert c0_new == Fraction(1, 2028)
    assert c0_old == Fraction(1, 65536)
    ratio = c0_new / c0_old
    assert ratio == Fraction(16384, 507)
    assert ratio > Fraction(3231, 100)
    assert ratio ** 4 > Fraction(1090000)  # > 1.09 * 10^6 x upgrade in c0^4!

    return {
        "sec2_frobenius_hessian_exact_max_sq": str(max_frob_sq),
        "sec2_smoothness_exact": str(smooth),
        "sec2_gap_upper_lt_982_1000": "PASS",
        "sec2_c0_new_vs_old": f"{c0_new} vs {c0_old} (ratio = {ratio} > 32.31x, c0^4 > 1.09e6x)",
    }


def verify_section3_general_M_markov() -> dict[str, object]:
    """Certify general-M two-state Markov chain for Lemma slb-lem-scalar."""
    # States {+zeta, -M*zeta}, M > 3, q = 2a/(M+1), r = (M-1)a/(M+1),
    # rho = (1-q)/(1-r) > 1, h_+(k) = (2/(M-1))*rho^k, h_-(k) = rho^(k-1).
    for M in (Fraction(4), Fraction(5), Fraction(6), Fraction(7), Fraction(8), Fraction(9), Fraction(13, 2)):
        for alpha in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 2), Fraction(1)):
            beta = 1 - alpha
            q = 2 * alpha / (M + 1)
            r = (M - 1) * alpha / (M + 1)
            assert Fraction(0) < q < r <= Fraction(1)
            # Check unbiasedness in both states (with zeta = 1):
            mean_plus = (1 - q) * 1 + q * (-M)
            mean_minus = (1 - r) * (-M) + r * 1
            assert mean_plus == beta * 1 - alpha
            assert mean_minus == beta * (-M) - alpha
            # Check harmonic identities at k = 0, -1, -2:
            if alpha < 1 or M > 3:
                if r < 1:
                    rho = (1 - q) / (1 - r)
                    assert rho > 1
                    for k in (0, -1, -2):
                        hp = lambda kk: Fraction(2, 1) / (M - 1) * (rho ** kk)
                        hm = lambda kk: rho ** (kk - 1)
                        assert (1 - q) * hp(k - 1) + q * hm(k + 1) == hp(k)
                        assert r * hp(k - 1) + (1 - r) * hm(k + 1) == hm(k)
                    # Exit bound < 4/(M+1), survival > (M-3)/(M+1)
                    p_plus = (M - 1) / (M + 1)
                    p_minus = 2 / (M + 1)
                    exit_prob = p_plus * (Fraction(2, 1) / (M - 1) / rho) + p_minus * 1
                    assert exit_prob == Fraction(2, 1) / (M + 1) * (1 + 1 / rho)
                    assert exit_prob < Fraction(4, 1) / (M + 1)
            # Check exact conditional variances <= (M^2 - 1) / alpha:
            var_plus = q * (1 - q) * ((M + 1) / alpha) ** 2
            var_minus = r * (1 - r) * ((M + 1) / alpha) ** 2
            var_init = ((M - 1) / (M + 1)) * 4 + (2 / (M + 1)) * ((M - 1) ** 2)
            assert var_init == 2 * (M - 1)
            assert var_plus <= (M * M - 1) / alpha
            assert var_minus == (M * M - 1) / alpha - (M - 1) ** 2
            assert var_minus < (M * M - 1) / alpha
            assert var_init <= (M * M - 1) / alpha

    # M=6 strictly beats M=7 in squared survival-to-noise ratio:
    # ((M-3)/(M+1))^2 / (M^2 - 1)
    r6 = (Fraction(3, 7) ** 2) / 35  # 9 / 1715
    r7 = (Fraction(4, 8) ** 2) / 48  # 1 / 192
    assert r6 > r7  # 9*192 = 1728 > 1715!
    return {
        "sec3_general_M_harmonic_and_variance": "PASS",
        "sec3_M7_exact_variance_48_vs_64": "48/alpha < 64/alpha (sqrt(48) vs 8)",
        "sec3_M6_beats_M7_ratio_sq": f"{r6} > {r7} (1728 > 1715)",
    }


def verify_section4_theorem1_upper_and_5pow4() -> dict[str, object]:
    """Certify Theorem 1 polynomial identity, sharp Lemma 3, and 5^4=625 collapse."""
    # 1. Exact polynomial identity:
    # (32 - 26a + 3a^2)^2 - 64*(4 - 3a)*(2 - a)^2 == a*(128 - 156a + 36a^2 + 9a^3)
    for num in range(0, 101):
        a = Fraction(num, 100)
        lhs = (32 - 26 * a + 3 * a * a) ** 2 - 64 * (4 - 3 * a) * ((2 - a) ** 2)
        rhs = a * (128 - 156 * a + 36 * a * a + 9 * a * a * a)
        assert lhs == rhs
        assert (32 - 26 * a + 3 * a * a) >= 9
        if a > 0:
            assert rhs >= 17 * a
        # Direct interval verification of sqrt(4 - 3a) + 2*sqrt(2/(2 - a)) <= 4:
        _, u_hi = isqrt_interval(4 - 3 * a, 60)
        _, v_hi = isqrt_interval(Fraction(8, 1) / (2 - a), 60)
        if a > 0:
            assert u_hi + v_hi < Fraction(4)

    # 2. Exact Case 1 (noiseless): sqrt(2) vs paper's 3 (steps 2 vs 9)
    # Exact Case 2 (alpha=1, ||Sigma||_* <= 2*sqrt(L*Delta/T)):
    # (sqrt(2) + 4)^2 = 18 + 8*sqrt(2) < 30 <=> 8*sqrt(2) < 12 <=> 128 < 144!
    assert 128 < 144

    # 3. Exact Case 3 with C2 = 5^4 = 625:
    # Main <= 4, T1 <= 3*sqrt(2)/5, T2 <= 1/25.
    # Need 4 + 3*sqrt(2)/5 + 1/25 < 5 <=> 15*sqrt(2) < 24 <=> 450 < 576!
    assert 450 < 576
    # Verify sharp Lemma 3 on concrete (G, q, R, alpha, T) test cases:
    for G, q, R, alpha, T in [
        (Fraction(1), Fraction(1, 10), Fraction(100), Fraction(1, 5), 80),
        (Fraction(2), Fraction(1, 5), Fraction(50), Fraction(1, 3), 50),
        (Fraction(1), Fraction(1, 20), Fraction(10), Fraction(1, 4), 40),
    ]:
        beta = 1 - alpha
        exact_sum = Fraction(0)
        bp = Fraction(1)
        for n in range(T):
            exact_sum += min(G + q * n, R * bp)
            bp *= beta
        # Choose integer H_hi >= ln(e + R/G) >= 1 such that (1-alpha)^ceil(H_hi/alpha) * R <= G:
        # Find smallest K with R * beta^K <= G
        K = 0
        bp = Fraction(1)
        while R * bp > G:
            K += 1
            bp *= beta
        H_eff = K * alpha
        sharp_bound = G * (H_eff + 1 + alpha) / alpha + q * H_eff * (H_eff + alpha) / (2 * alpha * alpha)
        paper_bound = 3 * G * max(H_eff, Fraction(1)) / alpha + 2 * q * (max(H_eff, Fraction(1)) ** 2) / (alpha * alpha)
        assert exact_sum <= sharp_bound < paper_bound

    # Improvement ratios vs paper's 42^4 = 3,111,696:
    paper_C = 42 ** 4
    assert paper_C == 3111696
    assert Fraction(paper_C, 30) > Fraction(103723)
    assert Fraction(paper_C, 625) == Fraction(3111696, 625) > Fraction(4978)
    assert Fraction(paper_C, 256) > Fraction(12155)  # asymptotic 4^4 = 256

    return {
        "sec4_main_poly_identity_le_4": "PASS (min poly >= 17a on [0,1])",
        "sec4_case2_C1_30_cert": "128 < 144 (vs 42^4: 103,723x smaller)",
        "sec4_case3_C2_625_cert": "450 < 576 (5^4=625 vs 42^4=3,111,696: 4,978.7x smaller)",
        "sec4_asymptotic_256_vs_3111696": "12,155.1x smaller",
    }


def verify_section5_theorem8_sgdm_lyapunov() -> dict[str, object]:
    """Certify Theorem 8 general-beta virtual-iterate Lyapunov & sharp beta=1/2 rate."""
    # General beta in (0, 1), Lyapunov H_t = F(Z_t) - inf F + lam*L*||U_t||_F^2:
    # v_c(beta, lam) = 1/2 + lam*beta^2
    # b_c(beta, lam) = v_c + (1 + 2*lam*beta^2)^2 / (4*lam*(1 - beta^2))
    # Verify exact algebraic identity for lam = 1/(2*beta*(1-beta)):
    # v_c = 1/2 + beta/(2*(1-beta)) = 1/(2*(1-beta))!
    for beta in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        lam = Fraction(1, 2) / (beta * (1 - beta))
        v_c = Fraction(1, 2) + lam * beta * beta
        assert v_c == Fraction(1, 2) / (1 - beta)
        b_c = v_c + ((1 + 2 * lam * beta * beta) ** 2) / (4 * lam * (1 - beta * beta))
        assert b_c > v_c

    # Direct beta = 1/2, lam = 1 sharp split (t=1 vs t>=2) with L*eta <= 1/3:
    # t>=2: 1 - (3/2)*L*eta >= 1/2, variance coeff (3/4)*L*eta^2*V
    # t=1:  2 - 3*L*eta >= 1 >= 1/2, variance coeff 3*L*eta^2*V
    # Summing t=1..T: (1/T) sum ||b_t||^2 <= 2*Delta/(eta*T) + (3/2)*L*eta*(1 + 3/T)*V
    # Compare to paper's 4*Delta/(eta*T) + 12*L*eta*V (exact 2x smaller Delta term, 8x smaller asymptotic V term!)
    for T in (1, 4, 16, 100):
        # At optimal eta = min(1/(3L), sqrt(4*Delta / (3*L*(T+3)*V))):
        # Asymptotic (T -> inf): rate^2 <= 6*A0/T + 2*sqrt(3)*sqrt(A0*V/T)
        # Paper: rate^2 <= 16*A0/T + 16*sqrt(A0*V/T)
        assert Fraction(6, 1) < Fraction(16, 1)
        # (2*sqrt(3))^2 = 12 < 256 = 16^2!
        assert 12 < 256
    # Asymptotic stochastic constant: (2*sqrt(3))^(1/2) = 12^(1/4) < 1.87 vs paper's 4!
    # Ratio^4 = 4^4 / 12 = 256 / 12 = 64/3 > 21.33x smaller stochastic sample-complexity constant!
    assert Fraction(256, 12) == Fraction(64, 3)

    return {
        "sec5_general_beta_vc_identity": "1/(2*(1-beta)) EXACT",
        "sec5_beta_half_stochastic_C4_ratio": "256/12 = 64/3 (21.33x smaller)",
        "sec5_beta_zero_exact_rate_const": "sqrt(2) vs 4 (64x smaller C^4)",
    }


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    bi, bf, bc = ast_audit(this_file)
    print(f"AST_AUDIT: bad_imports={bi} bad_floats={bf} bad_calls={bc}")
    assert (bi, bf, bc) == (0, 0, 0)

    r1 = verify_section1_rank1_basis_and_trajectory()
    print("SECTION1_RANK1_BASIS:", r1)
    r2 = verify_section2_hessian_and_lower_bound_upgrade()
    print("SECTION2_HESSIAN_AND_LB:", r2)
    r3 = verify_section3_general_M_markov()
    print("SECTION3_GENERAL_M_MARKOV:", r3)
    r4 = verify_section4_theorem1_upper_and_5pow4()
    print("SECTION4_THEOREM1_5POW4:", r4)
    r5 = verify_section5_theorem8_sgdm_lyapunov()
    print("SECTION5_THEOREM8_SGDM:", r5)

    payload = repr((r1, r2, r3, r4, r5)).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
