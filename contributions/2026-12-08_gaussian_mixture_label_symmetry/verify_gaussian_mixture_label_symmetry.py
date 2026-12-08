"""Zero-float exact-Q verifier for arXiv:2612.11344 (Gaussian Mixture Label Symmetry)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mix_moments(p: Fraction, mu1: Fraction, mu2: Fraction, v: Fraction) -> tuple[Fraction, Fraction]:
    mean = p * mu1 + (Fraction(1) - p) * mu2
    var = v + p * (Fraction(1) - p) * (mu1 - mu2) ** 2
    return mean, var


def main() -> None:
    cases = [
        (Fraction(1, 3), Fraction(-1, 2), Fraction(5, 2), Fraction(3, 4)),
        (Fraction(2, 5), Fraction(1, 1), Fraction(1, 1), Fraction(1, 2)),
        (Fraction(3, 4), Fraction(0, 1), Fraction(4, 1), Fraction(2, 1)),
    ]
    digests = []
    for p, m1, m2, v in cases:
        mn1, vr1 = mix_moments(p, m1, m2, v)
        mn2, vr2 = mix_moments(Fraction(1) - p, m2, m1, v)
        assert mn1 == mn2 and vr1 == vr2
        assert vr1 >= v
        digests.append({"mean": f"{mn1.numerator}/{mn1.denominator}", "var": f"{vr1.numerator}/{vr1.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
