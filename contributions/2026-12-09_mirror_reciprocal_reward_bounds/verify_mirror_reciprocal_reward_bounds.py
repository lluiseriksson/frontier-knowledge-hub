"""Exact-Q verifier for arXiv:2612.11000 (MIRROR reciprocal GRPO & jerk penalty)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_mirror_reward(
    r_fmt: Fraction,
    r_align: Fraction,
    r_sim: Fraction,
    r_rec: Fraction,
    r_phy: Fraction,
    ratio: Fraction,
    adv: Fraction,
    eps: Fraction,
) -> dict[str, str]:
    assert Fraction(-1, 1) <= r_phy <= Fraction(0, 1)
    assert Fraction(0, 1) <= r_fmt <= 1 and Fraction(0, 1) < eps < Fraction(1, 2)
    task_r = Fraction(1, 5) * r_fmt + Fraction(3, 2) * r_align + r_sim + r_rec
    tot_r = task_r + Fraction(2, 5) * r_phy
    assert tot_r <= task_r
    clipped = max(1 - eps, min(1 + eps, ratio))
    surr = min(ratio * adv, clipped * adv)
    assert surr <= ratio * adv and surr <= clipped * adv
    return {"task_r": str(task_r), "tot_r": str(tot_r), "surr": str(surr)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(4, 5), Fraction(3, 4), Fraction(2, 3), Fraction(-1, 4), Fraction(5, 4), Fraction(2, 1), Fraction(1, 5)),
        (Fraction(1, 1), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(0, 1), Fraction(9, 10), Fraction(-3, 2), Fraction(1, 5)),
        (Fraction(0, 1), Fraction(2, 5), Fraction(1, 4), Fraction(1, 5), Fraction(-1, 2), Fraction(7, 10), Fraction(1, 1), Fraction(1, 5)),
    ]
    out = [check_mirror_reward(*c) for c in cases]
    assert out[0]["surr"] == "12/5" and out[1]["tot_r"] == out[1]["task_r"]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
