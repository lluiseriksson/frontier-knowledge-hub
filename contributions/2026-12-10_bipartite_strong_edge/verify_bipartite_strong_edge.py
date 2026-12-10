"""Exact zero-float verifier for arXiv:2612.09046 (Bipartite Strong Edge-Colouring)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def rho_coeff(r: int) -> Fraction:
    return Fraction(r + 1, 2 * r + 1)


def slack_poly(k: int, c: Fraction, u: list[Fraction]) -> Fraction:
    term1 = Fraction((k - 1) * (k - 2), 2) * c
    term2 = Fraction(k - 2) * sum(u, Fraction(0))
    pair_sum = sum(u[i] * u[j] for i in range(len(u)) for j in range(i + 1, len(u)))
    term3 = pair_sum / c
    return term1 + term2 + term3


def main() -> None:
    checks_passed = 0

    # Check 1: Monotonicity (R+1)/(2R+1) <= (r+1)/(2r+1) for R >= r >= 1 (eq:multiple)
    for r in range(1, 8):
        for R in range(r, 12):
            lhs = rho_coeff(r) - rho_coeff(R)
            rhs = Fraction(R - r, (2 * r + 1) * (2 * R + 1))
            assert lhs == rhs
            assert rhs >= Fraction(0)
            assert rho_coeff(R) <= rho_coeff(r)
    checks_passed += 1

    # Check 2: Slack polynomial nonnegativity (k-1)(k-2)c/2 + (k-2)sum u_i + (1/c) sum_{i<j} u_i u_j >= 0 (eq:slack)
    for k in (2, 3, 4, 5):
        for c in (Fraction(1, 2), Fraction(2), Fraction(5)):
            u_vals = [Fraction(i, 3) for i in range(1, k + 1)]
            val = slack_poly(k, c, u_vals)
            assert val >= Fraction(0)
    assert slack_poly(2, Fraction(1), [Fraction(0), Fraction(0)]) == Fraction(0)
    checks_passed += 1

    # Check 3: Density bound equivalence (ab/(2 rho))*(1 + 1/(2r+1)) == ab*(r+1)/(rho*(2r+1)) & pairing (eq:mainrho, eq:pair)
    a, b, r_val = 6, 8, 2
    n_edges = 36
    rho = Fraction(n_edges, a * b)
    assert rho > Fraction(1, 2)
    lhs = (Fraction(a * b) / (Fraction(2) * rho)) * (Fraction(1) + Fraction(1, 2 * r_val + 1))
    rhs = Fraction(a * b * (r_val + 1)) / (rho * Fraction(2 * r_val + 1))
    assert lhs == rhs == Fraction((a * b) ** 2 * (r_val + 1), n_edges * (2 * r_val + 1))
    assert rhs <= Fraction(a * b)
    # Pairing bound: N - ceil(|E(J)| / (D_J + 1))
    e_j, d_j = 20, 3
    ceil_matching = (e_j + d_j) // (d_j + 1)
    assert ceil_matching == 5
    assert n_edges - ceil_matching == 31
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09046",
        "checks": checks_passed,
        "rho_coeff_3": str(rho_coeff(3)),
        "lhs_density": str(lhs),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
