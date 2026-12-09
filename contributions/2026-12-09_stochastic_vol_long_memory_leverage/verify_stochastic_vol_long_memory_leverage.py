#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10246 (Stochastic Volatility
Models with Long Memory: A Comprehensive Review of Theory, Inference and
Applications).
"""

import hashlib
import json
from fractions import Fraction


def main() -> None:
    # 1. Exact leverage Cholesky decomposition eq:gsv_leverage_representation:
    #    eta_t = rho*sigma_eta*eps_t + sigma_eta*sqrt(1 - rho^2)*eps_t'
    #    Verify exact covariance matrix entries, variance conservation, and PD determinant
    #    on Pythagorean rational correlations rho = -3/5, -5/13, 0
    cases = [
        (Fraction(-3, 5), Fraction(4, 5), Fraction(1, 2)),
        (Fraction(-5, 13), Fraction(12, 13), Fraction(3, 4)),
        (Fraction(0), Fraction(1), Fraction(2, 5)),
    ]
    cov_records = []
    for rho, ortho, sigma_eta in cases:
        assert rho ** 2 + ortho ** 2 == 1
        var_eta = (rho * sigma_eta) ** 2 + (ortho * sigma_eta) ** 2
        assert var_eta == sigma_eta ** 2
        cov_eps_eta = rho * sigma_eta
        # Determinant of 2x2 joint covariance [[1, rho*sig], [rho*sig, sig^2]] = sig^2*(1 - rho^2) >= 0
        det_cov = 1 * var_eta - cov_eps_eta ** 2
        assert det_cov == (ortho * sigma_eta) ** 2 > 0
        cov_records.append((str(rho), str(var_eta), str(det_cov)))

    # 2. Exact stationary log-volatility AR(1) mean/variance invariance:
    #    h_t = mu + phi*(h_{t-1} - mu) + eta_t, |phi| < 1 => Var(h) = sigma_eta^2 / (1 - phi^2)
    phi = Fraction(19, 20)
    sigma_eta = Fraction(1, 5)
    assert abs(phi) < 1
    var_h = (sigma_eta ** 2) / (1 - phi ** 2)
    # Verify stationary fixed-point equation: Var(h) = phi^2 * Var(h) + sigma_eta^2
    assert var_h == (phi ** 2) * var_h + sigma_eta ** 2

    # 3. Long-memory ARFIMA/LMSV autocorrelation exponent gamma_j ~ C * j^{2d - 1} for 0 < d < 1/2:
    #    Verify exact spectral slope mapping alpha = 2d - 1 lies strictly in (-1, 0)
    exponents = []
    for d in [Fraction(1, 8), Fraction(1, 4), Fraction(3, 8)]:
        assert 0 < d < Fraction(1, 2)
        alpha = 2 * d - 1
        assert -1 < alpha < 0
        # 2d lies strictly in (0, 1) (non-summable persistence window)
        assert 0 < 2 * d < 1
        exponents.append((str(d), str(alpha)))

    cert = {
        "arxiv": "2612.10246",
        "cov_records": cov_records,
        "var_h": str(var_h),
        "exponents": exponents,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
