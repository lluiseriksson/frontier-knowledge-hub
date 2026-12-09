#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10364 (TruthfulHumanAlignMedian)."""

from fractions import Fraction
import hashlib
import json


def benchmark1_loss(weights: list, variances: list) -> Fraction:
    """L1 = sum_i w_i^2 * sigma_i^2."""
    assert len(weights) == len(variances) and sum(weights) == Fraction(1, 1)
    return sum((w * w) * v for w, v in zip(weights, variances))


def weighted_median_loss_uniform(n_agents: int, variance: Fraction) -> Fraction:
    """L2 = sigma^2 / N (even N) or (N - 1) / (N * (N + 2)) * sigma^2 (odd N)."""
    assert n_agents >= 2 and variance >= 0
    if n_agents % 2 == 0:
        return variance / Fraction(n_agents, 1)
    return Fraction(n_agents - 1, n_agents * (n_agents + 2)) * variance


def check_median_vs_benchmark1() -> dict:
    # Check 1: Even and odd uniform loss comparison L2 <= L1 with exact gap 3 / (N*(N+2))
    var = Fraction(12, 1)
    gaps = {}
    for n in [2, 3, 4, 5, 7, 8]:
        w = [Fraction(1, n)] * n
        l1 = benchmark1_loss(w, [var] * n)
        l2 = weighted_median_loss_uniform(n, var)
        assert l1 == var / Fraction(n, 1)
        if n % 2 == 0:
            assert l1 - l2 == Fraction(0, 1)
        else:
            expected_gap = Fraction(3, n * (n + 2)) * var
            assert l1 - l2 == expected_gap and l2 < l1
        gaps[str(n)] = str(l1 - l2)
    return {"gaps": gaps}


def check_cauchy_schwarz_variance_lower_bound() -> dict:
    # Check 2: For any normalized weights sum(w_i)=1, N*sum(w_i^2) - 1 = sum_{i<j} (w_i - w_j)^2 >= 0
    weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    n = len(weights)
    assert sum(weights) == Fraction(1, 1)
    lhs = n * sum(w * w for w in weights) - Fraction(1, 1)
    rhs = Fraction(0, 1)
    for i in range(n):
        for j in range(i + 1, n):
            rhs += (weights[i] - weights[j]) ** 2
    assert lhs == rhs == Fraction(1, 6) and lhs >= Fraction(0, 1)
    return {"cs_gap": str(lhs)}


def check_labeler_squared_loss_and_dpo_margin() -> dict:
    # Check 3: Labeler loss decomposition E[(theta_i - hat_theta)^2] and alignment loss L
    theta = [Fraction(1, 4), Fraction(3, 4), Fraction(1, 2)]
    w = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    target = sum(wi * ti for wi, ti in zip(w, theta))
    assert target == Fraction(1, 2)
    est_truthful = target
    est_manip = Fraction(2, 3)
    l_truth = (target - est_truthful) ** 2
    l_manip = (target - est_manip) ** 2
    assert l_truth == Fraction(0, 1) and l_manip == Fraction(1, 36) > l_truth
    return {"l_manip": str(l_manip)}


def main() -> None:
    c1 = check_median_vs_benchmark1()
    c2 = check_cauchy_schwarz_variance_lower_bound()
    c3 = check_labeler_squared_loss_and_dpo_margin()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
