"""Exact-rational verifier for arXiv:2612.17216 (Elastic Curve Optimization)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Discrete trapezoidal L^2 quadrature weights sum to n so ds * sum w_i == 1
    for n in (2, 5, 12, 32):
        w = [Fraction(1, 2)] + [Fraction(1, 1)] * (n - 1) + [Fraction(1, 2)]
        assert len(w) == n + 1
        assert sum(w) == Fraction(n, 1)
        ds = Fraction(1, n)
        assert ds * sum(w) == Fraction(1, 1)
    checks_passed += 1

    # Check 2: Discrete adjoint identity sum_{j=0}^{m-1} (D_t eta)_j p_j == sum_{j=0}^m eta_j (D_t^* p)_j
    m = 4
    dt = Fraction(1, m)
    eta = [Fraction(1, 3), Fraction(-2, 5), Fraction(7, 4), Fraction(1, 2), Fraction(3, 1)]
    p = [Fraction(2, 1), Fraction(-1, 2), Fraction(3, 4), Fraction(5, 3)]
    d_eta = [(eta[j + 1] - eta[j]) / dt for j in range(m)]
    lhs = sum(d_eta[j] * p[j] for j in range(m))
    d_star_p = (
        [-p[0] / dt]
        + [(p[j - 1] - p[j]) / dt for j in range(1, m)]
        + [p[m - 1] / dt]
    )
    rhs = sum(eta[j] * d_star_p[j] for j in range(m + 1))
    assert lhs == rhs
    assert sum(d_star_p) == Fraction(0, 1)
    checks_passed += 1

    # Check 3: Grad1 discrete elastic Laplacian divergence conservation sum_{i=0}^n grad_i == 0
    q = [Fraction(2, 1), Fraction(5, 2), Fraction(-1, 3), Fraction(4, 1), Fraction(1, 2)]
    grad_q = (
        [q[0] - q[1]]
        + [2 * q[i] - q[i - 1] - q[i + 1] for i in range(1, len(q) - 1)]
        + [q[-1] - q[-2]]
    )
    assert sum(grad_q) == Fraction(0, 1)
    # Discrete elastic energy E_{n,m}(u) >= 0 sum of squares
    lam = Fraction(1, 4)
    ds_val = Fraction(1, len(q) - 1)
    energy = (lam / 2) * sum((q[i + 1] - q[i]) * (q[i + 1] - q[i]) for i in range(len(q) - 1)) * ds_val
    assert energy > 0
    checks_passed += 1

    payload = {
        "arxiv": "2612.17216",
        "adjoint_inner": str(lhs),
        "laplacian_sum": str(sum(grad_q)),
        "discrete_energy": str(energy),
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
