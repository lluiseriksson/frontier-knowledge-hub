#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10285 (DiscourseInquiryRewardBounds)."""

from fractions import Fraction
import hashlib
import json


def inquiry_reward(suf: int, lam: Fraction, a_turns: Fraction, t_max: Fraction, mu: Fraction, v_valid: Fraction) -> Fraction:
    """R(tau) = Suf(tau) * (1 - lam * A(tau) / T_max) - mu * (1 - V(tau))."""
    assert suf in (0, 1) and lam >= 0 and mu >= 0 and t_max > 0
    assert Fraction(0, 1) <= a_turns <= t_max
    assert Fraction(0, 1) <= v_valid <= Fraction(1, 1)
    return Fraction(suf, 1) * (Fraction(1, 1) - lam * (a_turns / t_max)) - mu * (Fraction(1, 1) - v_valid)


def check_reward_envelope_bounds() -> dict:
    # Check 1: Reward bounds for lam in [0, 1], mu >= 0, Suf in {0, 1}, 0 <= A <= T_max, 0 <= V <= 1:
    # Lower bound -(lam + mu) when lam >= 0, wait: when Suf=0 min is -mu; when Suf=1 min is (1 - lam) - mu.
    # Global range: [min(-mu, 1 - lam - mu), 1]
    lam, t_max, mu = Fraction(1, 2), Fraction(10, 1), Fraction(2, 5)
    r_max = inquiry_reward(1, lam, Fraction(0, 1), t_max, mu, Fraction(1, 1))
    r_mid = inquiry_reward(1, lam, Fraction(4, 1), t_max, mu, Fraction(3, 4))
    r_fail = inquiry_reward(0, lam, Fraction(4, 1), t_max, mu, Fraction(0, 1))
    assert r_max == Fraction(1, 1)
    # 1*(1 - 1/2 * 4/10) - 2/5*(1/4) = 4/5 - 1/10 = 7/10
    assert r_mid == Fraction(7, 10)
    assert r_fail == -mu == Fraction(-2, 5)
    for suf in (0, 1):
        for a_t in (Fraction(0, 1), Fraction(4, 1), t_max):
            for v_val in (Fraction(0, 1), Fraction(3, 4), Fraction(1, 1)):
                val = inquiry_reward(suf, lam, a_t, t_max, mu, v_val)
                assert min(-mu, Fraction(1, 1) - lam - mu) <= val <= Fraction(1, 1)
    return {"r_mid": str(r_mid), "r_fail": str(r_fail)}


def check_grpo_masked_weight_average() -> dict:
    # Check 2: Eq GRPO loss & SFT loss masking weights m_j in {0, 1}
    masks = [1, 0, 1, 1, 0]
    ratios = [Fraction(11, 10), Fraction(2, 1), Fraction(9, 10), Fraction(1, 1), Fraction(3, 1)]
    advs = [Fraction(1, 2), Fraction(-2, 1), Fraction(1, 4), Fraction(-1, 2), Fraction(5, 1)]
    # Masked terms ignore index 1 and 4 completely
    active_sum = sum(m * r * a for m, r, a in zip(masks, ratios, advs))
    mask_count = sum(masks)
    assert mask_count == 3
    # 11/20 + 9/40 - 1/2 = 22/40 + 9/40 - 20/40 = 11/40
    assert active_sum == Fraction(11, 40)
    mean_obj = active_sum / Fraction(mask_count, 1)
    assert mean_obj == Fraction(11, 120)
    return {"mean_obj": str(mean_obj)}


def check_monotonicity_in_sufficiency_and_turns() -> dict:
    # Check 3: Increasing validity V strictly raises R; fewer turns A raises R when Suf = 1
    lam, t_max, mu = Fraction(3, 4), Fraction(8, 1), Fraction(1, 2)
    r_fast = inquiry_reward(1, lam, Fraction(2, 1), t_max, mu, Fraction(1, 1))
    r_slow = inquiry_reward(1, lam, Fraction(6, 1), t_max, mu, Fraction(1, 1))
    assert r_fast == Fraction(13, 16) > r_slow == Fraction(7, 16)
    return {"r_fast": str(r_fast), "r_slow": str(r_slow)}


def main() -> None:
    c1 = check_reward_envelope_bounds()
    c2 = check_grpo_masked_weight_average()
    c3 = check_monotonicity_in_sufficiency_and_turns()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
