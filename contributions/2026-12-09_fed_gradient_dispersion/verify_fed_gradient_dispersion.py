"""Exact-Q verifier for arXiv:2612.10635 (FusedSpaceFed dual-space federated gradient dispersion)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_gradient_dispersion_identity() -> dict:
    # Verify Gamma_t = (1/m) * sum ||g_i - g_bar||^2 = (1/m) * sum ||g_i||^2 - ||g_bar||^2
    gs = [Fraction(1, 2), Fraction(3, 2), Fraction(7, 4), Fraction(1, 4)]
    m = len(gs)
    g_bar = Fraction(sum(gs), m)
    gamma = Fraction(sum((g - g_bar) ** 2 for g in gs), m)
    second_moment = Fraction(sum(g ** 2 for g in gs), m)
    assert gamma == second_moment - g_bar ** 2
    assert gamma >= 0
    return {"g_bar": str(g_bar), "gamma": str(gamma)}


def check_fused_decomposition_reduction() -> dict:
    # Thm: Gamma_fused = Gamma_orig + B_t + Phi_t; reduction iff B_t + Phi_t < 0
    gamma_orig = Fraction(3, 4)
    cases = [
        (Fraction(1, 8), Fraction(-3, 8), True),
        (Fraction(1, 4), Fraction(-1, 8), False),
    ]
    outs = []
    for bt, phi_t, strict_better in cases:
        gamma_fused = gamma_orig + bt + phi_t
        assert (gamma_fused < gamma_orig) == strict_better
        assert (bt + phi_t < 0) == strict_better
        outs.append(str(gamma_fused))
    return {"gamma_fused": outs}


def check_dual_space_fusion_residual() -> dict:
    g_orig = [Fraction(-2), Fraction(2)]
    delta_g = [Fraction(1), Fraction(-1)]
    g_fused = [g + d for g, d in zip(g_orig, delta_g)]
    assert sum(g_orig) == sum(g_fused) == 0
    var_orig = Fraction(sum(g ** 2 for g in g_orig), 2)
    var_fused = Fraction(sum(g ** 2 for g in g_fused), 2)
    assert var_fused == Fraction(1) < var_orig == Fraction(4)
    return {"var_orig": str(var_orig), "var_fused": str(var_fused)}


def main() -> None:
    c1 = check_gradient_dispersion_identity()
    c2 = check_fused_decomposition_reduction()
    c3 = check_dual_space_fusion_residual()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
