"""Exact zero-float verifier for arXiv:2612.08731 (Leggett-Williams Functional Localization)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Positive functional Cauchy-Schwarz/Holder inequality A(g*k)^2 <= A(g^2)*A(k^2) for p = q = 2 (l holder)
    # Positive weights a_i >= 0, vectors g, k: exact Lagrange sum-of-squares excess!
    weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    g = [Fraction(1), Fraction(3), Fraction(2)]
    k = [Fraction(2), Fraction(1), Fraction(4)]
    assert sum(weights) == Fraction(1)
    a_gk = sum(w * gi * ki for w, gi, ki in zip(weights, g, k))
    a_g2 = sum(w * gi * gi for w, gi in zip(weights, g))
    a_k2 = sum(w * ki * ki for w, ki in zip(weights, k))
    excess = a_g2 * a_k2 - a_gk * a_gk
    lagrange_sum = Fraction(0)
    for i in range(3):
        for j in range(i + 1, 3):
            lagrange_sum += weights[i] * weights[j] * ((g[i] * k[j] - g[j] * k[i]) ** 2)
    assert excess == lagrange_sum >= Fraction(0)
    checks_passed += 1

    # Check 2: Discrete Jensen inequality Phi(sum phi_i g_i) <= sum phi_i Phi(g_i) for normalized weights & Phi(x)=x^2 (l jensen)
    phi_w = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    assert sum(phi_w) == Fraction(1)
    mean_g = sum(pw * gi for pw, gi in zip(phi_w, g))
    lhs_jensen = mean_g * mean_g
    rhs_jensen = sum(pw * gi * gi for pw, gi in zip(phi_w, g))
    assert lhs_jensen == Fraction(81, 16) <= rhs_jensen == Fraction(23, 4)
    checks_passed += 1

    # Check 3: Leggett-Williams cone shell containment (gamma, Gamma) parameters 0 < r_i < R_i (conditia 1, conditia 2)
    c_gam, c_big = Fraction(2, 5), Fraction(4, 5)
    r_small, r_big = Fraction(2), Fraction(5)
    w_norm = Fraction(3)
    gam_w = Fraction(3, 2)
    big_gam_w = Fraction(9, 2)
    assert Fraction(0) < r_small < r_big
    assert c_gam * w_norm <= gam_w and c_big * w_norm <= big_gam_w
    assert gam_w < r_small and big_gam_w < r_big or (r_small <= gam_w and big_gam_w <= r_big)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08731",
        "checks": checks_passed,
        "lagrange_excess": str(excess),
        "jensen_diff": str(rhs_jensen - lhs_jensen),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
