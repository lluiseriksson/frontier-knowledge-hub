"""Exact-Q verifier for arXiv:2612.11050 (soft-F1 harmonic-arithmetic bound & DIoU scaling)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_soft_f1(scores: list[Fraction], m: int, n: int, diou: Fraction) -> dict[str, str]:
    assert m >= 1 and n >= 1 and Fraction(-1, 1) <= diou <= Fraction(1, 1)
    s_sum = sum(scores)
    p = s_sum / m
    r = s_sum / n
    f1 = (2 * p * r) / (p + r) if p + r > 0 else Fraction(0, 1)
    am = (p + r) / 2
    assert f1 <= am
    assert f1 * (p + r) == 2 * p * r
    s_sar = (diou + 1) / 2
    assert Fraction(0, 1) <= s_sar <= Fraction(1, 1)
    return {"p": str(p), "r": str(r), "f1": str(f1), "s_sar": str(s_sar)}


def main() -> None:
    cases = [
        ([Fraction(3, 4), Fraction(1, 2)], 2, 4, Fraction(1, 3)),
        ([Fraction(1, 1), Fraction(1, 1)], 2, 2, Fraction(1, 1)),
        ([Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)], 4, 2, Fraction(-1, 2)),
    ]
    out = [check_soft_f1(*c) for c in cases]
    assert out[0]["p"] == "5/8" and out[0]["r"] == "5/16" and out[0]["f1"] == "5/12"
    assert out[1]["f1"] == "1" and out[1]["s_sar"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
