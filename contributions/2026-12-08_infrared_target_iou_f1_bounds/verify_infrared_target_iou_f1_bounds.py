"""Zero-float exact-Q verifier for arXiv:2612.11300 (Infrared Target IoU & F1)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def confusion_metrics(tp: int, g: int, p: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    assert 0 <= tp <= min(g, p) and g + p - tp > 0
    iou = Fraction(tp, g + p - tp)
    prec = Fraction(tp, p) if p > 0 else Fraction(0)
    rec = Fraction(tp, g) if g > 0 else Fraction(0)
    f1 = (2 * prec * rec) / (prec + rec) if (prec + rec) > 0 else Fraction(0)
    assert f1 == Fraction(2 * tp, g + p)
    assert Fraction(0) <= iou <= f1 <= Fraction(1)
    assert iou * (Fraction(2) - f1) == f1
    return iou, prec, rec, f1


def main() -> None:
    cases = [(12, 15, 16), (8, 8, 8), (0, 10, 5), (25, 30, 40)]
    digests = []
    for tp, g, p in cases:
        iou, pr, rc, f1 = confusion_metrics(tp, g, p)
        digests.append({"iou": f"{iou.numerator}/{iou.denominator}", "f1": f"{f1.numerator}/{f1.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
