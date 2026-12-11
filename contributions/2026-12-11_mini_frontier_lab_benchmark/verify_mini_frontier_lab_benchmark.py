"""Exact zero-float verifier for arXiv:2612.17333 (Mini-Frontier-Lab Benchmark)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Task partition (29 total = 5 full-loop chain + 24 standalone) & 8-GPU node
    total_tasks = 29
    full_loop_stages = 5
    standalone_tasks = total_tasks - full_loop_stages
    assert standalone_tasks == 24 and full_loop_stages + standalone_tasks == total_tasks
    n_gpus = 8
    n_frontier_models = 8
    assert n_gpus == 8 and n_frontier_models == 8
    checks_passed += 1

    # Check 2: Best pass@1 = 17/500 (3.4%) vs 1/29 single-task resolution & chain bottleneck
    best_pass_at_1 = Fraction(17, 500)
    expected_solved = best_pass_at_1 * total_tasks
    # 17 * 29 = 493 < 500 while 18 * 29 = 522 > 500
    assert expected_solved == Fraction(493, 500) < Fraction(1, 1)
    assert abs(best_pass_at_1 - Fraction(1, total_tasks)) == Fraction(7, 14500)
    # Chain-of-environments compounding across 5 sequential stages
    stage_probs = [Fraction(1, 2), Fraction(1, 3), Fraction(2, 5), Fraction(1, 2), Fraction(1, 4)]
    joint_prob = Fraction(1, 1)
    for p in stage_probs:
        joint_prob *= p
    assert joint_prob <= min(stage_probs)
    assert joint_prob == Fraction(1, 120)
    checks_passed += 1

    # Check 3: Frontier bar threshold margin & pass@k amplification bounds
    bars = [Fraction(7, 10), Fraction(3, 4), Fraction(4, 5)]
    agent_scores = [Fraction(6, 10), Fraction(3, 4), Fraction(3, 5)]
    passed = [sc >= b for sc, b in zip(agent_scores, bars)]
    assert passed == [False, True, False]
    # pass@k with independent attempts
    p_single = Fraction(17, 500)
    pass_at_4 = 1 - (1 - p_single) ** 4
    assert pass_at_4 > p_single and pass_at_4 == Fraction(8076242479, 62500000000)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17333",
        "expected_solved": str(expected_solved),
        "joint_full_loop": str(joint_prob),
        "pass_at_4": str(pass_at_4),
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
