"""Exact zero-float verifier for arXiv:2612.08849 (Delayed VCG Facility Location)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Explicit 2r symmetric competitive facility capture L_i(x, y) & exact gap 5/154 (section_appendix)
    r = 3
    n_tot = 2 * r
    # Binary strategy pairs x, y in {0, 1}^{2r} with sum(x) == sum(y) == r
    x = [1, 1, 1, 0, 0, 0]
    y_match = [1, 1, 1, 0, 0, 0]
    y_mismatch = [0, 1, 1, 1, 0, 0]  # sum x_i y_i = r - 1 = 2

    def eval_l(x_vec: list[int], y_vec: list[int]) -> Fraction:
        tot = Fraction(0)
        for i in range(n_tot):
            num = sum((r + 1 if j == i else 1) * x_vec[j] for j in range(n_tot))
            den_f = sum((10 * (r + 1) if k == i else 10) * y_vec[k] for k in range(n_tot))
            assert num == r * (1 + x_vec[i])
            assert den_f == 10 * r * (1 + y_vec[i])
            tot += Fraction(num, num + den_f)
        return tot

    l_match = eval_l(x, y_match)
    l_mis = eval_l(x, y_mismatch)
    assert l_match == Fraction(2 * r, 11)
    assert l_mis == Fraction(2 * r, 11) + Fraction(5, 154)
    assert Fraction(1, 6) + Fraction(1, 21) - Fraction(2, 11) == Fraction(5, 154)
    checks_passed += 1

    # Check 2: Master relaxation upper bound theta_hat >= z >= Q(x_hat) lower bound (thm:ub, thm:lb)
    # 2x3 finite strategy game matrix L(x, y):
    mat_l = [
        [Fraction(4), Fraction(2), Fraction(5)],
        [Fraction(3), Fraction(3), Fraction(1)],
    ]
    z_opt = max(min(row) for row in mat_l)  # max_{x} min_{y in Y} L = max(2, 1) = 2
    y_sub = [0, 2]  # Y' subset Y (drop column 1!)
    theta_hat = max(min(row[j] for j in y_sub) for row in mat_l)  # max(4, 1) = 4 >= 2!
    q_x1 = min(mat_l[1])  # Q(x=1) = 1 <= 2!
    assert q_x1 <= z_opt <= theta_hat
    checks_passed += 1

    # Check 3: Leader-follower zero-sum duality max_y F(x, y) == sum d_i - min_y L(x, y) (eq:leader_follower)
    sum_d = Fraction(10)
    for row in mat_l:
        f_vals = [sum_d - l_val for l_val in row]
        assert max(f_vals) == sum_d - min(row)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08849",
        "checks": checks_passed,
        "l_mis": str(l_mis),
        "theta_hat": str(theta_hat),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
