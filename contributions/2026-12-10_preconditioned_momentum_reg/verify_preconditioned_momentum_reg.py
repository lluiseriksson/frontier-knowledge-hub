"""Exact zero-float verifier for arXiv:2612.08755 (Preconditioned & Momentum Linear Regression)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Effective source-capacity exponents nu = (2a - 1)/a^2 & rho = max(0, (1/b - nu)/(1 - nu)) (thm:main-upper)
    # Test pairs (a, b):
    # - a=2, b=3/2: nu = 3/4, 1 - nu = 1/4, 1/b = 2/3 < 3/4 => rho = 0!
    # - a=3, b=3/2: nu = 5/9, 1 - nu = 4/9, 1/b = 2/3 > 5/9 => rho = (2/3 - 5/9)/(4/9) = (1/9)/(4/9) = 1/4!
    # - Also verify algebraic identity 1 - nu = ((a - 1)^2) / a^2!
    cases = [
        (Fraction(2), Fraction(3, 2), Fraction(3, 4), Fraction(0)),
        (Fraction(3), Fraction(3, 2), Fraction(5, 9), Fraction(1, 4)),
        (Fraction(4), Fraction(5, 4), Fraction(7, 16), Fraction(29, 45)),
    ]
    for a, b, exp_nu, exp_rho in cases:
        nu = (Fraction(2) * a - Fraction(1)) / (a * a)
        assert nu == exp_nu
        assert Fraction(1) - nu == ((a - Fraction(1)) ** 2) / (a * a)
        raw_rho = (Fraction(1) / b - nu) / (Fraction(1) - nu)
        rho = raw_rho if raw_rho > Fraction(0) else Fraction(0)
        assert rho == exp_rho
    checks_passed += 1

    # Check 2: Exact Hessian excess risk E(w) = (1/2) ||w - w_*||_H^2 and spectral decay envelope (eq:excess-risk, eq:spectral-source)
    lambdas = [Fraction(1), Fraction(1, 4), Fraction(1, 9)]
    w_diff = [Fraction(1, 2), Fraction(-1), Fraction(3, 2)]
    ex_risk = Fraction(1, 2) * sum(lam * d * d for lam, d in zip(lambdas, w_diff))
    # (1/2)*(1/4 + 1/4 + 1/4) = 3/8!
    assert ex_risk == Fraction(3, 8) >= Fraction(0)
    # Spectral source envelope c_- i^{-2} <= lam_i <= c_+ i^{-2} with c_- = 1/2, c_+ = 1:
    for i, lam in enumerate(lambdas, start=1):
        assert Fraction(1, 2 * i * i) <= lam <= Fraction(1, i * i)
    checks_passed += 1

    # Check 3: Minimax statistical lower bound (3/256) sum_{i=1}^d min(A i^{-b}, sigma^2 / N) (eq:prelim-lower)
    big_a, big_b = Fraction(8), 2
    sigma_sq, n_samples = Fraction(9), 16
    noise_floor = sigma_sq / Fraction(n_samples)
    terms = [min(big_a / Fraction(i ** big_b), noise_floor) for i in range(1, 5)]
    # i=1: min(8, 9/16)=9/16; i=2: min(2, 9/16)=9/16; i=3: min(8/9, 9/16)=9/16; i=4: min(1/2, 9/16)=1/2
    minimax_lb = Fraction(3, 256) * sum(terms)
    assert terms == [Fraction(9, 16), Fraction(9, 16), Fraction(9, 16), Fraction(1, 2)]
    assert minimax_lb == Fraction(3, 256) * Fraction(35, 16) == Fraction(105, 4096) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08755",
        "checks": checks_passed,
        "ex_risk": str(ex_risk),
        "minimax_lb": str(minimax_lb),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
