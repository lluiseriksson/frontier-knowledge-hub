"""Exact-Q verifier for arXiv:2612.11042 (TAIL token-level ICL utility & attention mass)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_tail_utility(z_pos: list[Fraction], z_neg: list[Fraction], attn: list[Fraction]) -> dict[str, str]:
    assert len(z_pos) == len(z_neg) == len(attn) >= 2
    utils = [zp - zm for zp, zm in zip(z_pos, z_neg)]
    seq_util = sum(utils)
    assert seq_util == sum(z_pos) - sum(z_neg)
    weighted = sum(a * u for a, u in zip(attn, utils))
    assert all(Fraction(0, 1) <= a <= Fraction(1, 1) for a in attn)
    if all(u >= 0 for u in utils):
        assert 0 <= weighted <= seq_util
    return {"seq_util": str(seq_util), "weighted": str(weighted), "attn_sum": str(sum(attn))}


def main() -> None:
    cases = [
        ([Fraction(3, 2), Fraction(1, 4), Fraction(2, 1)], [Fraction(1, 2), Fraction(0, 1), Fraction(1, 1)], [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]),
        ([Fraction(-1, 2), Fraction(-1, 4)], [Fraction(-1, 1), Fraction(-3, 4)], [Fraction(3, 5), Fraction(2, 5)]),
        ([Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 3), Fraction(1, 3)], [Fraction(0, 1), Fraction(1, 1)]),
    ]
    out = [check_tail_utility(*c) for c in cases]
    assert out[0]["seq_util"] == "9/4" and out[0]["weighted"] == "13/16"
    assert out[1]["seq_util"] == "1" and out[2]["weighted"] == "1/3"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
