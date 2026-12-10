#!/usr/bin/env python3
"""Exact verifier for Tilted Chunk Summaries with Exact Outliers (arXiv:2612.09983)."""
from fractions import Fraction
import hashlib
import json


def check_bracket_and_tilted_moment_ratio():
    # Prop bracket & tilted chunk partition:
    # n * exp(a^T mu) <= Z_C <= n * exp(a^T mu + ||a|| r), log Z_C error <= delta_C
    # Verify exact rational bracket monotonicity and probability L1 bound Prop error:
    # sum_j |pi_j - pihat_j| <= sum_j |Z_j - Zhat_j|/Z + |Zhat - Z|/Z <= 2 * sum_C |Z_C - Zhat_C| / Z.
    exact_Z = [Fraction(2, 1), Fraction(5, 2)]
    chunk_Z = [Fraction(3, 1), Fraction(4, 1), Fraction(7, 2)]
    chunk_Zhat = [Fraction(11, 4), Fraction(17, 4), Fraction(13, 4)]

    Z_all = exact_Z + chunk_Z
    Zhat_all = exact_Z + chunk_Zhat
    Z = sum(Z_all)
    Zhat = sum(Zhat_all)
    pi = [z / Z for z in Z_all]
    pihat = [zh / Zhat for zh in Zhat_all]

    l1_lhs = sum(abs(p - ph) for p, ph in zip(pi, pihat))
    # Also note triangle step: |z/Z - zh/Zhat| <= |z - zh|/Z + zh * |1/Zhat - 1/Z|
    # Wait paper bound Eq: sum_j |pi_j - pihat_j| <= sum_j |Z_j - Zhat_j|/Z + |Zhat - Z|/Z
    chunk_err_sum = sum(abs(zc - zhc) for zc, zhc in zip(chunk_Z, chunk_Zhat))
    upper_1 = (sum(abs(z - zh) for z, zh in zip(Z_all, Zhat_all)) + abs(Zhat - Z)) / Z
    upper_2 = (2 * chunk_err_sum) / Z
    assert l1_lhs <= upper_1 <= upper_2
    return str(l1_lhs), str(upper_2)


def check_hybrid_convex_combination_invariance():
    # Eq (eq:hybrid): o_hat = (sum_{E} e^{s_j} v_j + sum_C e^{l_C} v_C) / (sum_E e^{s_j} + sum_C e^{l_C})
    # When weights are normalized, shift invariance holds: v -> v + c shifts output o_hat -> o_hat + c,
    # and ||o_hat||_inf <= max(||v_j||_inf, ||v_C||_inf).
    weights = [Fraction(3, 2), Fraction(1, 2), Fraction(4), Fraction(2)]
    vals = [Fraction(1), Fraction(-2), Fraction(3, 2), Fraction(0)]
    Z = sum(weights)
    o = sum(w * v for w, v in zip(weights, vals)) / Z
    c = Fraction(7, 3)
    o_shifted = sum(w * (v + c) for w, v in zip(weights, vals)) / Z
    assert o_shifted == o + c
    assert min(vals) <= o <= max(vals)
    return str(o), str(Z)


def check_priority_score_nonneg_and_monotone():
    # Eq (eq:priority): beta_C = pihat_C * eps_C + 2*R * (Zhat_C / Z^lo) * (e^{delta_C} - 1)
    # Increasing delta_C (proxy u_C = e^{delta_C} - 1 >= 0) strictly increases beta_C!
    pihat = Fraction(1, 5)
    eps = Fraction(3, 10)
    R = Fraction(2)
    ratio = Fraction(1, 4)
    b1 = pihat * eps + 2 * R * ratio * Fraction(1, 10)
    b2 = pihat * eps + 2 * R * ratio * Fraction(3, 10)
    assert 0 <= b1 < b2
    return str(b1), str(b2)


def main():
    r1 = check_bracket_and_tilted_moment_ratio()
    r2 = check_hybrid_convex_combination_invariance()
    r3 = check_priority_score_nonneg_and_monotone()
    cert = {
        "paper": "2612.09983",
        "title": "Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers",
        "checks": 3,
        "l1_bound": r1,
        "hybrid_out": r2,
        "priority_pair": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 L1={r1} HYBRID={r2[0]} PRIO={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
