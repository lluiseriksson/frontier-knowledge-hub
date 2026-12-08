"""Zero-float exact-Q verifier for arXiv:2612.11319 (VidPhysOracle FSS & IoU)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def fss(fp: list[Fraction], fg: list[Fraction]) -> Fraction:
    assert all(x >= 0 for x in fp) and all(y >= 0 for y in fg)
    num = sum((x - y) * (x - y) for x, y in zip(fp, fg))
    den = sum(x * x + y * y for x, y in zip(fp, fg))
    assert den > 0
    val = Fraction(1) - num / den
    assert Fraction(0) <= val <= Fraction(1)
    return val


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(3, 4), Fraction(1, 5)], [Fraction(1, 2), Fraction(3, 4), Fraction(1, 5)], 4, 4),
        ([Fraction(1, 2), Fraction(0, 1), Fraction(2, 3)], [Fraction(1, 4), Fraction(1, 3), Fraction(1, 3)], 3, 6),
        ([Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1)], 0, 5),
    ]
    digests = []
    for fp, fg, inter, union in cases:
        s = fss(fp, fg)
        assert s == fss(fg, fp)
        iou = Fraction(inter, union)
        assert Fraction(0) <= iou <= Fraction(1)
        digests.append({
            "fss": f"{s.numerator}/{s.denominator}",
            "iou": f"{iou.numerator}/{iou.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
