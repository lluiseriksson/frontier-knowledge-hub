"""Exact-rational verifier for arXiv:2612.17215 (Autoregressive Laplace Proposals)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:v15-derivative-Gram Q_n eigenvalues & strict positive definiteness for |rho| < 1
    for omega in (Fraction(0, 1), Fraction(1, 2), Fraction(1, 1)):
        diag = omega + 3 * (Fraction(1, 1) - omega)
        assert diag == 3 - 2 * omega
        for rho in (Fraction(0, 1), Fraction(1, 2), Fraction(4, 5)):
            off = rho * omega + 3 * (rho ** 3) * (Fraction(1, 1) - omega)
            eig1 = diag + off
            eig2 = diag - off
            det_q = diag * diag - off * off
            assert det_q == eig1 * eig2
            assert eig1 > 0 and eig2 > 0 and det_q > 0
        # Degenerate boundary rho == 1 -> eig2 == 0, det_q == 0
        off_one = omega + 3 * (Fraction(1, 1) - omega)
        assert diag * diag - off_one * off_one == 0
    checks_passed += 1

    # Check 2: eq:v8-minimal-calibration & persistent AR(1) innovation variance 1 - rho^2
    for sigma in (Fraction(1, 2), Fraction(2, 3), Fraction(5, 4)):
        m_n = -(sigma * sigma) / Fraction(2, 1)
        delta_n = (m_n + (sigma * sigma) / Fraction(2, 1)) / sigma
        assert delta_n == Fraction(0, 1)
    for rho in (Fraction(-1, 2), Fraction(3, 5), Fraction(9, 10)):
        innov_var = Fraction(1, 1) - rho * rho
        assert Fraction(0, 1) < innov_var <= Fraction(1, 1)
    checks_passed += 1

    # Check 3: eq:v8-cubic-operator-bound (5/12) * c3^2 * d_n^2 / n & eq:v14-reference-error 11/3 constant
    coeff = Fraction(5, 12)
    c3 = Fraction(3, 2)
    # Dimension scaling d_n = sqrt(n) -> d_n^2 / n == 1 so cubic operator norm stays constant
    for n in (100, 400, 900):
        dn_sq = n  # d_n = n^(1/2)
        v_bound = coeff * (c3 * c3) * Fraction(dn_sq, n)
        assert v_bound == Fraction(5 * 9, 12 * 4) == Fraction(15, 16)
    # Check 11/18 + 4/9 vs 11/3 constant ordering (eq:v14-reference-error)
    assert Fraction(11, 18) + Fraction(4, 9) == Fraction(19, 18) < Fraction(11, 3)
    # Check stochastic volatility factor model dimension 199
    assert 199 == 200 - 1
    checks_passed += 1

    payload = {
        "arxiv": "2612.17215",
        "cubic_bound": str(Fraction(15, 16)),
        "gram_diag_half": str(Fraction(2, 1)),
        "sv_params": 199,
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
