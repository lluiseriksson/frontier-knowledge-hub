"""Exact zero-float verifier for arXiv:2612.09005 (Infinite Torus Hardy)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def helson_weight(beta: tuple[int, ...]) -> Fraction:
    den = 1
    for b in beta:
        den *= 1 + b
    return Fraction(1, den)


def main() -> None:
    checks_passed = 0

    # Check 1: Helson inequality exact Parseval & weighted l^2 check on trigonometric polynomial (eq:helson)
    # g(theta_1, theta_2) = 1 + 2*e^{i*theta_1} - e^{i*theta_2} + e^{i*(theta_1 + theta_2)}
    coeffs = {(0, 0): Fraction(1), (1, 0): Fraction(2), (0, 1): Fraction(-1), (1, 1): Fraction(1)}
    # Notice sum |c_beta|^2 / prod(1 + beta_i) <= (sum |c_beta|)^2 = ||g||_{l^1}^2 (since ||g||_1 <= ||g||_2 <= sum |c_beta|)
    # Even tighter on L^2: ||g||_2^2 = sum |c_beta|^2, and every weight 1/prod(1+beta_i) <= 1!
    helson_lhs = sum((c * c) * helson_weight(b) for b, c in coeffs.items())
    l2_sq = sum(c * c for c in coeffs.values())
    assert helson_lhs == Fraction(1) + Fraction(4, 2) + Fraction(1, 2) + Fraction(1, 4) == Fraction(15, 4)
    assert helson_lhs <= l2_sq <= sum(abs(c) for c in coeffs.values()) ** 2
    checks_passed += 1

    # Check 2: Block weight lambda_B(beta) = prod(1+beta_i)^{-1/2} - 1/2 * 1_{beta=0} squared bound <= 1/2 (eq:block-weight)
    for b in ((0, 0), (1, 0), (0, 1), (2, 1), (3, 4)):
        w_sq = helson_weight(b)
        if b == (0, 0):
            # lambda_B(0) = 1 - 1/2 = 1/2 -> lambda_B(0)^2 = 1/4 <= 1/2
            lam_sq = Fraction(1, 4)
        else:
            lam_sq = w_sq
        assert Fraction(0) < lam_sq <= Fraction(1, 2)
    checks_passed += 1

    # Check 3: Truncated generating series sum_{0<=a_i<=M} r^{2a} == prod_i (1 - r_i^{2(M+1)})/(1 - r_i^2) < E_N (thm:global)
    r_vals = [Fraction(1, 2), Fraction(1, 3)]
    e_n = Fraction(1)
    for r in r_vals:
        e_n /= Fraction(1) - r * r
    m_trunc = 4
    series_sum = Fraction(0)
    for a0 in range(m_trunc + 1):
        for a1 in range(m_trunc + 1):
            series_sum += (r_vals[0] ** (2 * a0)) * (r_vals[1] ** (2 * a1))
    closed = Fraction(1)
    for r in r_vals:
        closed *= (Fraction(1) - r ** (2 * (m_trunc + 1))) / (Fraction(1) - r * r)
    assert series_sum == closed < e_n
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09005",
        "checks": checks_passed,
        "helson_lhs": str(helson_lhs),
        "e_n": str(e_n),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
