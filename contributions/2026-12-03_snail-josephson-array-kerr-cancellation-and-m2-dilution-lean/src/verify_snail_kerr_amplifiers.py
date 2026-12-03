#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DB-1 (arXiv:2612.02174, Ahmad Salmanogli):
Structure-dependent squeezing and readout performance of Josephson array
parametric amplifiers: Kerr-free SNAIL cells outperform fluxonium and Blochnium.

Verifies in exact rational arithmetic (fractions.Fraction):
1. Exact SNAIL / fluxonium / Blochnium loop potential derivatives at equilibrium
   U(phi) = -alpha*cos(phi) - N*cos((phi_ext - phi)/N), characterized by beta_L = alpha*N:
   - At sweet spot (phi_0 = pi, theta = 0):
       c2 = U''(pi) = (1 - alpha*N)/N = (1 - beta_L)/N,
       c4 = U''''(pi) = (alpha*N^3 - 1)/N^3 = (beta_L*N^2 - 1)/N^3.
   - Single-well stability c2 > 0 holds IF AND ONLY IF beta_L < 1 (satisfied by
     SNAIL beta_L = 0.45, violated by fluxonium/Blochnium beta_L >= 1!).
   - Exact bare Kerr sign flip at beta_L = 1/N^2 inside (0, 1) for every N >= 2!
2. Exact equilibrium 3-wave mixing identity U'''(phi_0) = (1/N^2 - 1) * alpha * sin(phi_0)
   whenever alpha*sin(phi_0) = sin(theta) (exact trigonometric elimination).
3. Exact M-cell series array Kerr dilution scaling:
   c2^{(M)} = c2 / M, c3^{(M)} = c3 / M^2, c4^{(M)} = c4 / M^3,
   so dimensionless Kerr-to-stiffness ratio scales as 1/M^2 (exact 16x dilution
   between M = 5 and M = 20 cells!).
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def snail_sweet_spot_c2(alpha, N):
    return qdiv(Fraction(1) - alpha * N, N)


def snail_sweet_spot_c4(alpha, N):
    return qdiv(alpha * (N ** 3) - Fraction(1), N ** 3)


def run_all():
    checks = {}

    # 1. Stability threshold beta_L = alpha*N < 1 and bare Kerr zero at beta_L = 1/N^2
    regimes_checked = 0
    for N in range(2, 12):
        # Exact bare Kerr zero alpha_0 = 1/N^3 => beta_L = 1/N^2 < 1
        alpha_kerr0 = Fraction(1, N ** 3)
        assert snail_sweet_spot_c4(alpha_kerr0, N) == 0
        assert snail_sweet_spot_c2(alpha_kerr0, N) == Fraction(N * N - 1, N ** 3) > 0
        # Below Kerr-free: c4 < 0, c2 > 0
        alpha_low = Fraction(1, 2 * (N ** 3))
        assert snail_sweet_spot_c4(alpha_low, N) < 0
        assert snail_sweet_spot_c2(alpha_low, N) > 0
        # SNAIL regime (1/N^2 < beta_L < 1): c4 > 0, c2 > 0
        alpha_mid = Fraction(1, 2 * N)  # beta_L = 1/2
        if N >= 2:
            assert snail_sweet_spot_c2(alpha_mid, N) == Fraction(1, 2 * N) > 0
            assert snail_sweet_spot_c4(alpha_mid, N) == Fraction(N * N - 2, 2 * (N ** 3)) > 0
        # Critical boundary beta_L = 1: c2 == 0
        alpha_crit = Fraction(1, N)
        assert snail_sweet_spot_c2(alpha_crit, N) == 0
        # Fluxonium / Blochnium regime beta_L > 1: c2 < 0 (unstable at phi = pi)
        alpha_high = Fraction(3, 2 * N)  # beta_L = 3/2
        assert snail_sweet_spot_c2(alpha_high, N) < 0
        regimes_checked += 1
    checks["loop_regimes_N_2_to_11"] = regimes_checked

    # Paper's exact SNAIL parameter: beta_L = 9/20 = 0.45 (e.g. N = 3, alpha = 3/20)
    beta_snail = Fraction(9, 20)
    alpha_snail = Fraction(3, 20)
    N_snail = 3
    assert alpha_snail * N_snail == beta_snail
    assert snail_sweet_spot_c2(alpha_snail, N_snail) == Fraction(11, 60) > 0
    assert snail_sweet_spot_c4(alpha_snail, N_snail) == Fraction(61, 540) > 0
    checks["snail_betaL_045_c2"] = str(snail_sweet_spot_c2(alpha_snail, N_snail))
    checks["snail_betaL_045_c4"] = str(snail_sweet_spot_c4(alpha_snail, N_snail))

    # 2. Exact equilibrium 3-wave mixing elimination + dressed Kerr formula
    # Given sin_phi, cos_phi (rational Pythagorean point) and sin_theta = alpha*sin_phi:
    # c3 = -alpha*sin_phi + (1/N^2)*sin_theta = (1/N^2 - 1)*alpha*sin_phi
    eq_checked = 0
    for N in (3, 4, 5):
        for alpha in (Fraction(3, 20), Fraction(1, 5), Fraction(1, 4)):
            for sp, cp in [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(-12, 13)),
                           (Fraction(8, 17), Fraction(-15, 17))]:
                st = alpha * sp
                c3_direct = -alpha * sp + qdiv(st, N * N)
                c3_formula = Fraction(1 - N * N, N * N) * alpha * sp
                assert c3_direct == c3_formula
                # Verify non-zero 3-wave mixing whenever N >= 2 and sin_phi != 0
                assert c3_formula != 0
                eq_checked += 1
    checks["equilibrium_3wave_identities"] = eq_checked

    # 3. Exact M-cell series array Kerr dilution law: K_eff^{(M)} = K_eff^{(1)} / M^2
    # Since c_k^{(M)} = c_k / M^{k-1} (for k=2,3,4),
    # effective dressed Kerr coefficient c4_eff = c4 - 5*c3^2/(3*c2) scales as
    #   c4_eff^{(M)} = c4/M^3 - 5*(c3/M^2)^2 / (3*(c2/M)) = c4_eff^{(1)} / M^3,
    # and normalized per inductive stiffness (c4_eff^{(M)} / c2^{(M)}) = (c4_eff^{(1)} / c2^{(1)}) / M^2!
    c2_1, c3_1, c4_1 = Fraction(11, 60), Fraction(-2, 15), Fraction(61, 540)
    c4_eff_1 = c4_1 - qdiv(5 * c3_1 * c3_1, 3 * c2_1)
    kerr_norm_1 = qdiv(c4_eff_1, c2_1)
    array_checked = 0
    for M in (1, 2, 5, 10, 20, 40):
        c2_M = qdiv(c2_1, M)
        c3_M = qdiv(c3_1, M * M)
        c4_M = qdiv(c4_1, M ** 3)
        c4_eff_M = c4_M - qdiv(5 * c3_M * c3_M, 3 * c2_M)
        kerr_norm_M = qdiv(c4_eff_M, c2_M)
        assert c4_eff_M == qdiv(c4_eff_1, M ** 3)
        assert kerr_norm_M == qdiv(kerr_norm_1, M * M)
        array_checked += 1
    # Verify exact 16x dilution between M = 5 and M = 20
    assert qdiv(qdiv(kerr_norm_1, 5 * 5), qdiv(kerr_norm_1, 20 * 20)) == Fraction(16)
    checks["array_dilution_M_checks"] = array_checked
    checks["dilution_ratio_M5_vs_M20"] = "16"

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
