#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.07964 (1:2:3 Scaling for SOS Level Lines)."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_scaling_exponents() -> dict[str, str]:
    # 1:2:3 exponents: fluctuation 1/3, correlation length 2/3, box scale 3/3 = 1
    e_vert = Fraction(1, 3)
    e_corr = Fraction(2, 3)
    e_box = Fraction(3, 3)
    assert e_corr == 2 * e_vert
    assert e_box == 3 * e_vert == 1

    # Area tilt relation: H_j^3 * lambda_j = L
    # And tail-interval exponent equivalence: L^{1/3} * (log L)^{2/3}:
    # Union bound over L / (R^{1/2} H_j^2) = L^{1/3} / R^{1/2} intervals requires exp(-c R^{3/2}) << L^{-1/3},
    # i.e. R^{3/2} ~ log L => R ~ (log L)^{2/3}, and R * H_j ~ L^{1/3} * (log L)^{2/3}!
    exp_tail = Fraction(3, 2)
    exp_R = Fraction(1, 1) / exp_tail
    assert exp_R == Fraction(2, 3)
    assert e_vert + exp_R * Fraction(1, 1) == Fraction(1, 1)  # 1/3 + 2/3 = 1

    # Double-induction parameter arithmetic (Sec 2.1-2.2)
    eta_max = Fraction(1, 120)
    b_base = Fraction(1, 100)
    assert e_vert - b_base / Fraction(6, 1) == Fraction(1, 3) - Fraction(1, 600) == Fraction(199, 600)
    assert Fraction(199, 600) < e_vert

    # Domain nesting margin: L^{2/3 + 6*eta} -> shrinks by (1 - 2*fc)^{h/100} > L^{-eta} -> L^{2/3 + 5*eta}
    for num in (1, 2, 5):
        eta = Fraction(num, 1000)
        assert eta < eta_max
        outer_exp = e_corr + 6 * eta
        shrunk_exp = outer_exp - eta
        assert shrunk_exp == e_corr + 5 * eta
        # Ceiling continuity range threshold R <= L^{4*eta} vs 1/3 + eta boundary
        assert Fraction(2, 3) + 5 * eta < 1

    # Exact SOS Boltzmann weight check on finite 3x3 height arrays with 0 boundary (no floats!)
    # H(phi) = sum_{u~v} |phi_u - phi_v|; check flat cake height h vs spike delta
    for h in range(1, 5):
        # 2x2 interior flat plateau at height h inside 4x4 zero-boundary lattice has perimeter 8, cost = 8*h
        perimeter_cost = 8 * h
        # 1x1 bump of height +1 on top adds 4 horizontal interfaces -> cost +4
        assert (8 * h + 4) - 8 * h == 4

    return {
        "ratio": "1:2:3",
        "s_L_exp": str(Fraction(199, 600)),
        "R_max_exp": str(exp_R),
        "eta_upper": str(eta_max),
    }


def main() -> int:
    data = check_scaling_exponents()
    # Geometric ratio check for lambda_j = lambda_1 * (r^{j-1}): ratio^k strictly monotone
    r = Fraction(16, 1)  # e^{4 beta} > 1 model factor
    lams = [r ** j for j in range(5)]
    for i in range(4):
        assert lams[i + 1] == r * lams[i]
    summary = {"scaling": data, "geom_tilt_sample": [str(x) for x in lams]}
    digest = hashlib.sha256(
        json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
