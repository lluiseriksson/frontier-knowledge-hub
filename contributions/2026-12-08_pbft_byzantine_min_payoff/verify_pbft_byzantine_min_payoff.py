"""Exact-Q verifier for PBFT consensus epsilon-contamination worst-case commit utility p_R*R - (1 - p_R)*c = p_R*(R+c) - c (arXiv:2612.11166)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pbft_payoff_check(p_r: Fraction, reward: Fraction, penalty_c: Fraction):
    assert 0 <= p_r <= 1 and reward > 0 and penalty_c > 0
    u_min = p_r * reward - (1 - p_r) * penalty_c
    assert u_min == p_r * (reward + penalty_c) - penalty_c
    assert -penalty_c <= u_min <= reward
    p_thresh = penalty_c / (reward + penalty_c)
    assert (u_min >= 0) == (p_r >= p_thresh)
    return {"u_min": str(u_min), "p_thresh": str(p_thresh), "commit_ok": int(u_min >= 0)}


def main() -> None:
    cases = [
        (Fraction(3, 4), Fraction(10, 1), Fraction(2, 1)),
        (Fraction(1, 6), Fraction(10, 1), Fraction(2, 1)),
        (Fraction(1, 8), Fraction(10, 1), Fraction(2, 1)),
    ]
    out = [pbft_payoff_check(*c) for c in cases]
    assert out[0]["u_min"] == "7" and out[1]["u_min"] == "0" and out[2]["commit_ok"] == 0
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
