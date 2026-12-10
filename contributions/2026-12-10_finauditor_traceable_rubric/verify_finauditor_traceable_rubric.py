"""Exact zero-float verifier for arXiv:2612.08550 (FinAuditor Financial Decision Rubric & Returns)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Rubric score affine bijection s_d = 1 + (6/10) * r_bar_d in [1, 7] & 5-dim average (eq:rubric_mean, eq:rubric_score)
    raw_dim_scores = [
        [Fraction(8), Fraction(9), Fraction(7)],     # mean 8 -> s_1 = 29/5
        [Fraction(10), Fraction(10)],                # mean 10 -> s_2 = 7
        [Fraction(0), Fraction(0)],                  # mean 0 -> s_3 = 1
        [Fraction(5), Fraction(5), Fraction(5)],     # mean 5 -> s_4 = 4
        [Fraction(4), Fraction(6), Fraction(5)],     # mean 5 -> s_5 = 4
    ]
    s_dims = [Fraction(1) + Fraction(6, 10) * (sum(rs) / Fraction(len(rs))) for rs in raw_dim_scores]
    assert s_dims == [Fraction(29, 5), Fraction(7), Fraction(1), Fraction(4), Fraction(4)]
    assert all(Fraction(1) <= sd <= Fraction(7) for sd in s_dims)
    s_overall = sum(s_dims) / Fraction(5)
    assert s_overall == Fraction(109, 25) and Fraction(1) <= s_overall <= Fraction(7)
    checks_passed += 1

    # Check 2: Decision team accuracy a_j in [0, 1] exact binary match average (eq:team_acc)
    matches = [1, 1, 0, 1, 1, 0, 1, 1]
    a_j = Fraction(sum(matches), len(matches))
    assert a_j == Fraction(3, 4)
    assert Fraction(0) <= a_j <= Fraction(1)
    checks_passed += 1

    # Check 3: Multi-period exact return telescoping identity prod (1 + r_t) - 1 == P_T / P_0 - 1 (new.tex)
    prices = [Fraction(100), Fraction(110), Fraction(99), Fraction(132)]
    one_plus_r = [Fraction(1) + (prices[t] / prices[t - 1] - Fraction(1)) for t in range(1, len(prices))]
    prod_ret = Fraction(1)
    for factor in one_plus_r:
        prod_ret *= factor
    assert prod_ret - Fraction(1) == prices[-1] / prices[0] - Fraction(1) == Fraction(8, 25)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08550",
        "checks": checks_passed,
        "s_overall": str(s_overall),
        "a_j": str(a_j),
        "cum_return": str(prod_ret - Fraction(1)),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
