"""Exact-Q verifier for arXiv:2612.10486 (Rigidity of Blaschke Multipliers on Weighted Hardy Spaces)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def check_weighted_hardy_monomial_ratio() -> dict:
    # From eq: ||z^{n+1}||_lambda^2 / ||z^n||_lambda^2 == (n + 1) / (n + lambda)
    # Three regimes: lambda = 1 (classical Hardy H^2: ratio == 1);
    #                lambda > 1 (Bergman-type: ratio < 1);
    #                0 < lambda < 1 (Dirichlet-type: ratio > 1).
    results = {}
    for lam, tag in [(Fraction(1), "H2"), (Fraction(3), "Bergman3"), (Fraction(1, 2), "DirichletHalf")]:
        ratios = [Fraction(n + 1, n + lam) for n in range(6)]
        if lam == 1:
            assert all(r == 1 for r in ratios)
        elif lam > 1:
            assert all(r < 1 for r in ratios)
        else:
            assert all(r > 1 for r in ratios)
        results[tag] = str(ratios[2])
    return results


def check_pochhammer_norm_weight_recurrence() -> dict:
    # Norm weight w_n = n! / (lambda)_n satisfies w_{n+1} / w_n == (n + 1) / (n + lambda)
    lam = Fraction(5, 2)
    poch = Fraction(1)
    weights = [Fraction(1)]
    for n in range(5):
        poch *= (lam + n)
        w = Fraction(math.factorial(n + 1), poch)
        assert Fraction(w, weights[-1]) == Fraction(n + 1, n + lam)
        weights.append(w)
    return {"w5": str(weights[-1])}


def check_kernel_bergman_series_terms() -> dict:
    # K^lambda(z, w) coefficients c_n = (lambda)_n / n! == 1 / w_n strictly increasing for lambda > 1
    lam = Fraction(3)
    coeffs = [Fraction(math.comb(n + 2, 2)) for n in range(6)]  # (3)_n / n! == binom(n+2, 2)
    assert coeffs == [Fraction(1), Fraction(3), Fraction(6), Fraction(10), Fraction(15), Fraction(21)]
    assert all(coeffs[i] < coeffs[i + 1] for i in range(5))
    return {"c5": str(coeffs[5])}


def main() -> None:
    c1 = check_weighted_hardy_monomial_ratio()
    c2 = check_pochhammer_norm_weight_recurrence()
    c3 = check_kernel_bergman_series_terms()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
