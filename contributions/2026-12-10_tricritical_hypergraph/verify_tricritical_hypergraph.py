"""Exact zero-float verifier for arXiv:2612.09087 (Tricritical Hypergraph Dynamics)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def poly_rhs(rho: Fraction, A: Fraction, B: Fraction) -> Fraction:
    return -rho + (Fraction(1) - rho) * (A * rho + B * rho * rho)


def normal_form_rhs(rho: Fraction, A: Fraction, B: Fraction) -> Fraction:
    a = A - Fraction(1)
    b = B - A
    c = B
    return a * rho + b * rho * rho - c * (rho ** 3)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact algebraic equivalence of hypergraph mean-field ODE and cubic normal form (eq:AB, eq:nf)
    test_params = [
        (Fraction(1), Fraction(1)),      # Exact tricritical point: a=0, b=0, c=1
        (Fraction(6, 5), Fraction(7, 4)),
        (Fraction(4, 5), Fraction(3, 2)),
    ]
    for A, B in test_params:
        for rho in [Fraction(0), Fraction(1, 5), Fraction(2, 5), Fraction(3, 4), Fraction(1)]:
            assert poly_rhs(rho, A, B) == normal_form_rhs(rho, A, B)
        # Conservation identity on coefficients a + b + c == 2*B - 1
        a, b, c = A - Fraction(1), B - A, B
        assert a + b + c == Fraction(2) * B - Fraction(1)
    # At exact tricritical point A=B=1: rho_dot = -rho^3!
    assert normal_form_rhs(Fraction(1, 3), Fraction(1), Fraction(1)) == -Fraction(1, 27)
    checks_passed += 1

    # Check 2: Discrete finite-difference kernel b, c coefficients at order n = 4 (eq:abc)
    # Quadratic hypergraph degree multiplier g(j) = j*(j-1)/2 => g(0)=0, g(1)=0, g(2)=1, g(3)=3
    g = [j * (j - 1) // 2 for j in range(5)]
    d1 = [g[k + 1] - g[k] for k in range(3)]
    d2 = [d1[k + 1] - d1[k] for k in range(2)]
    d3 = [d2[1] - d2[0]]
    assert d2[0] == 1 and d3[0] == 0
    x = Fraction(3, 2)
    n = 4
    b_coef = x * (Fraction(n - 2, 2) * d2[0] - Fraction(1))
    c_coef = x * (Fraction(n - 2, 2) * d2[0] - Fraction((n - 2) * (n - 3), 6) * d3[0])
    assert b_coef == Fraction(0) and c_coef == Fraction(3, 2)
    checks_passed += 1

    # Check 3: Scaling invariants s_a, s_b under stochastic noise amplitude Gamma and size N (eq:u)
    N = Fraction(1000)
    Gamma = Fraction(1, 10)
    a_val = Fraction(1, 100)
    b_val = Fraction(1, 20)
    c_val = Fraction(8)  # c^(1/3) = 2 exact cube root!
    c_third = Fraction(2)
    # Wait: pick N/Gamma = 1000 / (1/10) = 10000; instead pick N/Gamma = 8000 => (N/Gamma)^(1/3) = 20 exact!
    Gamma_e = Fraction(1, 8)
    ratio = N / Gamma_e  # 8000 = 20^3!
    ratio_third = Fraction(20)
    assert ratio_third ** 3 == ratio
    s_a = a_val * (ratio_third ** 2) / c_third
    s_b = b_val * ratio_third / (c_third ** 2)
    assert s_a == Fraction(2) and s_b == Fraction(1, 4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09087",
        "checks": checks_passed,
        "tricritical_val": str(normal_form_rhs(Fraction(1, 3), Fraction(1), Fraction(1))),
        "b_coef_n4": str(b_coef),
        "s_a_exact": str(s_a),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
