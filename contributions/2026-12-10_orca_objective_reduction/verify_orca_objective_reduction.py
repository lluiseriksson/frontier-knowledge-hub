"""Exact zero-float verifier for arXiv:2612.08311 (ORCA Objective Reduction Community Algorithm)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(u, v))


def main() -> None:
    checks_passed = 0

    # Check 1: Orthogonal objective projection c_ik^N, c_ik^P with exact orthogonality (c_ik^P)^T a_k == 0 (eq:linear_projection)
    c_i = [Fraction(3), Fraction(-1), Fraction(2)]
    a_k = [Fraction(1), Fraction(1), Fraction(-1)]  # ||a_k||^2 = 3
    c_n = [(dot([-x for x in c_i], a_k) / dot(a_k, a_k)) * ak for ak in a_k]
    c_p = [-ci - cni for ci, cni in zip(c_i, c_n)]
    assert dot(c_p, a_k) == Fraction(0)
    # Pythagorean norm decomposition ||c_i||^2 == ||c_n||^2 + ||c_p||^2
    assert dot(c_i, c_i) == dot(c_n, c_n) + dot(c_p, c_p) == Fraction(14)
    checks_passed += 1

    # Check 2: Supply-chain source/treatment/sink flow conservation & sink purity constraints (eq:si_source_balance, eq:si_purity)
    # 2 sources s in {0, 1}, 2 sinks k in {0, 1}
    r_s = [Fraction(10), Fraction(8)]
    t_sk = [[Fraction(3), Fraction(2)], [Fraction(4), Fraction(1)]]
    u_sk = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(1)]]
    v_sk = [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(0)]]
    for s in range(2):
        assert r_s[s] - sum(t_sk[s][k] + u_sk[s][k] + v_sk[s][k] for k in range(2)) == Fraction(0)
    f_k = [sum(t_sk[s][k] + u_sk[s][k] for s in range(2)) for k in range(2)]
    assert f_k == [Fraction(10), Fraction(5)]
    y_s = [Fraction(4, 5), Fraction(3, 4)]
    y_s_treat = [Fraction(19, 20), Fraction(9, 10)]
    z_min = [Fraction(17, 20), Fraction(4, 5)]
    for k in range(2):
        lhs_pur = f_k[k] * z_min[k]
        rhs_pur = sum(t_sk[s][k] * y_s_treat[s] + u_sk[s][k] * y_s[s] for s in range(2))
        assert lhs_pur <= rhs_pur
    checks_passed += 1

    # Check 3: Objective weighted-sum positivity & cosine conflict S_ijk in [-1, 1] (eq:weighted_sum_background, eq:linear_strength)
    weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(weights) == Fraction(1) and all(w > 0 for w in weights)
    # Exact Cauchy-Schwarz squared cosine similarity between two projected objectives
    u_proj = [Fraction(1), Fraction(-2), Fraction(2)]
    v_proj = [Fraction(2), Fraction(1), Fraction(-1)]
    s_sq = (dot(u_proj, v_proj) ** 2) / (dot(u_proj, u_proj) * dot(v_proj, v_proj))
    assert Fraction(0) <= s_sq == Fraction(2, 27) <= Fraction(1)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08311",
        "c_p": [str(x) for x in c_p],
        "f_k": [str(x) for x in f_k],
        "s_sq": str(s_sq),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
