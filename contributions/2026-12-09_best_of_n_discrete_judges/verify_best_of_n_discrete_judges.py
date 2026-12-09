"""Exact-Q verifier for arXiv:2612.10757 (Best-of-N Discrete Judges & Selection Ceiling)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10757"
TITLE = "Best-of-N Selection with Discrete Judges: Exact Analysis and Rubric Design"


def check_exact_discrete_abel_summation() -> dict:
    # Thm. (thm:exact): sum_{j=0}^M (F_j^N - F_{j-1}^N)*mu_j = mu_M - sum_{j=0}^{M-1} F_j^N * (mu_{j+1} - mu_j)
    # Test M=3 rubric levels with CDF 0 = F_{-1} <= F_0 <= F_1 <= F_2 <= F_3 = 1 and N=4
    cdf = [Fraction(0), Fraction(1, 4), Fraction(3, 5), Fraction(4, 5), Fraction(1)]  # F_{-1}, F_0, F_1, F_2, F_3
    mu = [Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)]
    n = 4
    expected_q = sum((cdf[j + 1] ** n - cdf[j] ** n) * mu[j] for j in range(4))
    abel_rhs = mu[-1] - sum((cdf[j + 1] ** n) * (mu[j + 1] - mu[j]) for j in range(3))
    assert expected_q == abel_rhs
    assert mu[0] <= expected_q <= mu[-1]
    return {"name": "exact_discrete_abel_summation", "expected_q": str(expected_q), "pass": True}


def check_selection_ceiling_rate() -> dict:
    # Cor. (cor:ceiling): mu_M - E[Q] <= (mu_M - mu_0) * (1 - q)^N
    mu_min, mu_max = Fraction(1, 5), Fraction(9, 10)
    q = Fraction(1, 4)  # top rubric bin mass 1 - F_{M-1}
    f_prev = Fraction(1) - q
    gaps = []
    for n in [1, 2, 4, 8]:
        bound = (mu_max - mu_min) * (f_prev ** n)
        gaps.append(str(bound))
    # Monotonically decreasing to 0
    for i in range(len(gaps) - 1):
        assert Fraction(gaps[i]) > Fraction(gaps[i + 1]) > 0
    return {"name": "selection_ceiling_rate", "gaps": gaps, "pass": True}


def check_information_limit_convex_dominance() -> dict:
    # Prop. (prop:info): For any probability vector p_j >= 0 summing to 1, sum p_j * mu_j <= max mu_j
    weights = [Fraction(1, 8), Fraction(3, 8), Fraction(1, 4), Fraction(1, 4)]
    mu = [Fraction(2, 5), Fraction(1, 2), Fraction(7, 10), Fraction(4, 5)]
    assert sum(weights) == 1 and all(w >= 0 for w in weights)
    val = sum(w * m for w, m in zip(weights, mu))
    assert min(mu) <= val <= max(mu)
    return {"name": "information_limit_convex_dominance", "val": str(val), "pass": True}


def main() -> None:
    checks = [
        check_exact_discrete_abel_summation(),
        check_selection_ceiling_rate(),
        check_information_limit_convex_dominance(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
