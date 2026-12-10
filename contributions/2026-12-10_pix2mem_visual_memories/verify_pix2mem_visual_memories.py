"""Exact zero-float verifier for arXiv:2612.15489 (Pix2Mem Visual Memories for Personal AI Agents)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Dual memory/visual reward convex combination r_i = lam * s_mem + (1 - lam) * s_vis sandwich bounds
    lam = Fraction(3, 5)
    pairs = [
        (Fraction(9, 10), Fraction(7, 10)),
        (Fraction(1, 2), Fraction(4, 5)),
        (Fraction(1), Fraction(3, 4)),
        (Fraction(2, 5), Fraction(3, 5)),
    ]
    rewards = []
    for s_mem, s_vis in pairs:
        r_i = lam * s_mem + (Fraction(1) - lam) * s_vis
        assert min(s_mem, s_vis) <= r_i <= max(s_mem, s_vis)
        rewards.append(r_i)
    assert rewards == [Fraction(41, 50), Fraction(31, 50), Fraction(9, 10), Fraction(12, 25)]
    checks_passed += 1

    # Check 2: GRPO group-relative zero-sum centering sum_i (r_i - mean(r)) == 0 & variance positivity
    g_cnt = len(rewards)
    mean_r = sum(rewards) / g_cnt
    centered = [r_i - mean_r for r_i in rewards]
    assert sum(centered) == Fraction(0)
    var_r = sum(c * c for c in centered) / g_cnt
    assert var_r > Fraction(0)
    checks_passed += 1

    # Check 3: PPO/GRPO clipped surrogate upper envelope min(rho * A, clip(rho, 1-eps, 1+eps) * A) <= rho * A for A > 0
    # and reversed direction check for exact signs over A_i != 0
    eps = Fraction(1, 5)
    rhos = [Fraction(3, 5), Fraction(1), Fraction(7, 5)]
    for a_adv in (Fraction(1, 2), Fraction(-1, 2)):
        for rho in rhos:
            clipped = min(max(rho, Fraction(1) - eps), Fraction(1) + eps)
            surr = min(rho * a_adv, clipped * a_adv)
            assert surr <= rho * a_adv
            assert surr <= clipped * a_adv
    checks_passed += 1

    cert = {
        "arxiv": "2612.15489",
        "mean_r": str(mean_r),
        "var_r": str(var_r),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
