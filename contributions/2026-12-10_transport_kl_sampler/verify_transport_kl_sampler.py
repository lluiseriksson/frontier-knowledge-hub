"""Exact zero-float verifier for arXiv:2612.08976 (Transport KL RL Regularization)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Linear barycenter identity h_hat = h_v + alpha*(h_q - h_u) + gamma*(h_v - h_u) == (h_q + h_u + h_v)/3 (eq:xi, eq:thirds)
    alpha = Fraction(1, 3)
    gamma = Fraction(-2, 3)
    for h_q, h_u, h_v in (
        (Fraction(2), Fraction(5), Fraction(8)),
        (Fraction(-3, 2), Fraction(1, 4), Fraction(9, 4)),
    ):
        xi = alpha * (h_q - h_u) + gamma * (h_v - h_u)
        h_hat = h_v + xi
        assert h_hat == (h_q + h_u + h_v) / Fraction(3)
    checks_passed += 1

    # Check 2: Covariance matrix PSD & Schur complement E[X X^T] = [[2*s^2, s^2], [s^2, 2*s^2 + t^2]] (eq 17)
    sigma_sq = Fraction(3, 4)
    tau_sq = Fraction(1, 2)
    cov = [[Fraction(2) * sigma_sq, sigma_sq], [sigma_sq, Fraction(2) * sigma_sq + tau_sq]]
    det_cov = cov[0][0] * cov[1][1] - cov[0][1] * cov[1][0]
    assert det_cov == Fraction(3) * sigma_sq * sigma_sq + Fraction(2) * sigma_sq * tau_sq > Fraction(0)
    # Quadratic form u^T cov u > 0 on nonzero rational vectors
    for u0, u1 in ((Fraction(1), Fraction(0)), (Fraction(1), Fraction(-1)), (Fraction(2), Fraction(3))):
        q_form = cov[0][0] * u0 * u0 + Fraction(2) * cov[0][1] * u0 * u1 + cov[1][1] * u1 * u1
        assert q_form > Fraction(0)
    checks_passed += 1

    # Check 3: Score-covariance identity E[A*psi | c] = Cov(A, psi | c) + E[A | c]*E[psi | c] (eq:sc)
    probs = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    a_vals = [Fraction(2), Fraction(-1), Fraction(3)]
    psi_vals = [Fraction(1), Fraction(2), Fraction(0)]
    e_a = sum(p * a for p, a in zip(probs, a_vals))
    e_psi = sum(p * s for p, s in zip(probs, psi_vals))
    e_a_psi = sum(p * a * s for p, a, s in zip(probs, a_vals, psi_vals))
    cov_a_psi = sum(p * (a - e_a) * (s - e_psi) for p, a, s in zip(probs, a_vals, psi_vals))
    assert e_a_psi == cov_a_psi + e_a * e_psi
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08976",
        "checks": checks_passed,
        "det_cov": str(det_cov),
        "cov_a_psi": str(cov_a_psi),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
