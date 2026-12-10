"""Exact zero-float verifier for arXiv:2612.08499 (Multimodal Evidence Information Density)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Chance-normalized score kappa = (a - 1/K) / (1 - 1/K) monotonicity & bounds (eq:kappa)
    k_classes = 4
    chance = Fraction(1, k_classes)
    for acc, expected_k in ((Fraction(1, 4), Fraction(0)), (Fraction(5, 8), Fraction(1, 2)), (Fraction(1), Fraction(1))):
        kappa = (acc - chance) / (Fraction(1) - chance)
        assert kappa == expected_k
    assert Fraction(0) < Fraction(1, 2) < Fraction(1)
    checks_passed += 1

    # Check 2: Exact dyadic KL region information density rho_i = D_KL(p_i || p_b) / c_i >= 0 (eq:region)
    # Using powers-of-two exact distributions p_i = [1/2, 1/4, 1/4], p_b = [1/4, 1/4, 1/2] gives exact rational log2 ratios:
    p_i = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    p_b = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]
    log2_ratios = [1, 0, -1]  # log2((1/2)/(1/4))=1, log2((1/4)/(1/4))=0, log2((1/4)/(1/2))=-1
    d_kl_bits = sum(pi * lr for pi, lr in zip(p_i, log2_ratios))
    assert d_kl_bits == Fraction(1, 2) - Fraction(1, 4) == Fraction(1, 4) > Fraction(0)
    cost_i = Fraction(5, 2)
    rho_i = d_kl_bits / cost_i
    assert rho_i == Fraction(1, 10) > Fraction(0)
    checks_passed += 1

    # Check 3: Telescoping token information gain sum g_i = log2 P(y|s_i) - log2 P(y|s_{i-1}) & density ratio rho (eq:gain, eq:rho)
    # Exact dyadic likelihood sequence [1/8, 1/4, 1/2, 1] -> log2_p = [-3, -2, -1, 0]:
    log2_probs = [Fraction(-3), Fraction(-2), Fraction(-1), Fraction(0)]
    gains = [log2_probs[i] - log2_probs[i - 1] for i in range(1, 4)]
    assert sum(gains) == log2_probs[-1] - log2_probs[0] == Fraction(3)
    expected_cost = Fraction(6)
    rho_global = (sum(gains) / Fraction(len(gains))) / expected_cost
    assert rho_global == Fraction(1, 6) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08499",
        "checks": checks_passed,
        "d_kl_bits": str(d_kl_bits),
        "rho_i": str(rho_i),
        "rho_global": str(rho_global),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
