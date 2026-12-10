"""Exact zero-float verifier for arXiv:2612.08667 (Flow-Momentum Correlation Distribution)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Marginal zero-sum of joint residual Delta P(x, y) = P(x, y) - P_x(x) P_y(y)
    # 3x3 exact rational joint table P(x_i, y_j):
    x_vals = [Fraction(-1), Fraction(0), Fraction(2)]
    y_vals = [Fraction(1), Fraction(2), Fraction(4)]
    p_xy = [
        [Fraction(1, 10), Fraction(1, 10), Fraction(0)],
        [Fraction(1, 10), Fraction(1, 5), Fraction(1, 10)],
        [Fraction(0), Fraction(1, 10), Fraction(3, 10)],
    ]
    total_mass = sum(sum(row) for row in p_xy)
    assert total_mass == Fraction(1)
    p_x = [sum(row) for row in p_xy]
    p_y = [sum(p_xy[i][j] for i in range(3)) for j in range(3)]
    delta_p = [[p_xy[i][j] - p_x[i] * p_y[j] for j in range(3)] for i in range(3)]
    for i in range(3):
        assert sum(delta_p[i]) == Fraction(0)
    for j in range(3):
        assert sum(delta_p[i][j] for i in range(3)) == Fraction(0)
    checks_passed += 1

    # Check 2: Moment shift identity M_1(x_i) = sum_j y_j Delta P(x_i, y_j) & cov(x, y) == E[xy] - E[x]E[y]
    m1 = [sum(y_vals[j] * delta_p[i][j] for j in range(3)) for i in range(3)]
    assert sum(m1) == Fraction(0)
    cov_from_m1 = sum(x_vals[i] * m1[i] for i in range(3))
    ex = sum(x_vals[i] * p_x[i] for i in range(3))
    ey = sum(y_vals[j] * p_y[j] for j in range(3))
    exy = sum(x_vals[i] * y_vals[j] * p_xy[i][j] for i in range(3) for j in range(3))
    assert cov_from_m1 == exy - ex * ey == Fraction(47, 50) > Fraction(0)
    # Cauchy-Schwarz bound cov(x, y)^2 <= Var(x) * Var(y):
    var_x = sum(((x_vals[i] - ex) ** 2) * p_x[i] for i in range(3))
    var_y = sum(((y_vals[j] - ey) ** 2) * p_y[j] for j in range(3))
    assert cov_from_m1 ** 2 <= var_x * var_y
    checks_passed += 1

    # Check 3: Discrete event-wise transverse momentum mean [p_T] & zero-sum centered deviations (eq:mpt)
    pt_tracks = [Fraction(2, 5), Fraction(3, 5), Fraction(6, 5), Fraction(9, 5)]
    mean_pt = sum(pt_tracks) / Fraction(len(pt_tracks))
    assert mean_pt == Fraction(1)
    assert sum(p - mean_pt for p in pt_tracks) == Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08667",
        "checks": checks_passed,
        "cov": str(cov_from_m1),
        "mean_pt": str(mean_pt),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
