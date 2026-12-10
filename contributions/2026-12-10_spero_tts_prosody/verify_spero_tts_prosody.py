"""Exact zero-float verifier for arXiv:2612.08475 (Spero-1 TTS Prosody & GRPO/WiSE-FT)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def clip_val(x: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
    return min(max(x, lo), hi)


def main() -> None:
    checks_passed = 0

    # Check 1: Spero-1 naturalness convex combination weights sum == 1 & score bracket in [0, 1] (eq:snat)
    weights = [Fraction(3, 10), Fraction(3, 10), Fraction(1, 4), Fraction(3, 20)]
    assert sum(weights) == Fraction(1)
    sub_scores = [Fraction(4, 5), Fraction(9, 10), Fraction(3, 4), Fraction(2, 3)]
    s_nat = sum(w * s for w, s in zip(weights, sub_scores))
    assert s_nat == Fraction(319, 400)
    assert Fraction(0) <= s_nat <= Fraction(1)
    checks_passed += 1

    # Check 2: Prosody reward clipping [-7/20, +7/20] & GRPO zero-sum centered advantage sum A_i == 0 (eq:reward-prosody, eq:grpo-adv)
    r_prosody = clip_val((s_nat - Fraction(3, 4)) * Fraction(7, 10), Fraction(-7, 20), Fraction(7, 20))
    assert r_prosody == Fraction(133, 4000) and Fraction(-7, 20) <= r_prosody <= Fraction(7, 20)
    rewards = [Fraction(1), Fraction(-2), Fraction(3, 2), Fraction(-1, 2)]
    mean_r = sum(rewards) / Fraction(len(rewards))
    advantages = [r - mean_r for r in rewards]
    assert mean_r == Fraction(0) and sum(advantages) == Fraction(0)
    checks_passed += 1

    # Check 3: WiSE-FT anchor weight blend W(alpha) = W_0 + alpha * Delta W & FA2 overflow capacity threshold > 2^31 (eq:wiseft, eq:fa2-overflow)
    w0, dw = Fraction(2), Fraction(4)
    alphas = [Fraction(0), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    w_blends = [w0 + a * dw for a in alphas]
    assert w_blends == [Fraction(2), Fraction(4), Fraction(5), Fraction(6)]
    # Check 32-bit int32 threshold overflow condition from eq:fa2-overflow: B_cp=8, L_q=4096 -> ceil(L_q/128)=32, H=64, D=1024 => 8*32*128*64*1024 = 2^31 EXACT boundary, +1 strictly > 2^31:
    prod_boundary = 8 * 32 * 128 * 64 * 1024
    assert prod_boundary == 2 ** 31
    assert 9 * 32 * 128 * 64 * 1024 > 2 ** 31
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08475",
        "checks": checks_passed,
        "s_nat": str(s_nat),
        "r_prosody": str(r_prosody),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
