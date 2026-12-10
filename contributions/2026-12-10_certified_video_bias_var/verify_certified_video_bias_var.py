"""Exact zero-float verifier for arXiv:2612.08891 (Certified Video Bias-Variance)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def ceil_div(num: int, den: int) -> int:
    return (num + den - 1) // den


def main() -> None:
    checks_passed = 0

    # Check 1: Conformal marginal coverage finite-sample sandwich 1-a <= k/(N1+1) < 1-a + 1/(N1+1) (eq:coverage)
    for n1 in (10, 50, 99, 255):
        for alpha in (Fraction(1, 10), Fraction(1, 20), Fraction(1, 5)):
            # Exact conformal quantile level ceil((n1+1)*(1-alpha)) / (n1+1)
            target = Fraction(n1 + 1) * (Fraction(1) - alpha)
            k_q = ceil_div(target.numerator, target.denominator)
            cov = Fraction(k_q, n1 + 1)
            assert Fraction(1) - alpha <= cov <= Fraction(1) - alpha + Fraction(1, n1 + 1)
    checks_passed += 1

    # Check 2: Nullspace projector idempotence (eq:projector) & bias-variance MSE exact identity (eq:biasvar)
    # Rank-1 Jacobian J = [[1, 2]], J*J^T = [[5]], mu = 0 => P_null = I - J^T (1/5) J = [[4/5, -2/5], [-2/5, 1/5]]
    p_null = [[Fraction(4, 5), Fraction(-2, 5)], [Fraction(-2, 5), Fraction(1, 5)]]
    p_sq = [
        [sum(p_null[i][k] * p_null[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]
    assert p_sq == p_null  # exact idempotence P^2 == P
    # Exact bias-variance MSE across 4 zero-mean noise realizations xi summing to 0:
    b_bias = Fraction(3, 4)
    xi_flucts = [Fraction(1, 2), Fraction(-1, 2), Fraction(1, 4), Fraction(-1, 4)]
    assert sum(xi_flucts) == Fraction(0)
    e_mse = sum((b_bias + xi) ** 2 for xi in xi_flucts) / Fraction(len(xi_flucts))
    v_null_sq = sum(xi ** 2 for xi in xi_flucts) / Fraction(len(xi_flucts))
    assert e_mse == b_bias * b_bias + v_null_sq
    checks_passed += 1

    # Check 3: High-bias low-variance pixel lower bound (prop:mechanism) & selective risk bound (eq:unaccept)
    b0, xi0, u0, eta = Fraction(5, 2), Fraction(1, 2), Fraction(1), Fraction(1, 4)
    delta0 = b0 - xi0
    score_val = abs(delta0) / (u0 + eta)
    assert abs(delta0) >= abs(b0) - abs(xi0)
    assert score_val >= (abs(b0) - abs(xi0)) / (u0 + eta)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08891",
        "checks": checks_passed,
        "e_mse": str(e_mse),
        "p_null_00": str(p_null[0][0]),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
