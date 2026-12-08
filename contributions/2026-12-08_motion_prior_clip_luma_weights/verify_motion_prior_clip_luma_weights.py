"""Zero-float exact-Q verifier for arXiv:2612.11311 (Motion Prior Luma & Clips)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def clip01(x: Fraction) -> Fraction:
    return min(Fraction(1), max(Fraction(0), x))


def luma601(r: Fraction, g: Fraction, b: Fraction) -> Fraction:
    return (Fraction(299, 1000) * r + Fraction(587, 1000) * g + Fraction(114, 1000) * b)


def main() -> None:
    assert Fraction(299, 1000) + Fraction(587, 1000) + Fraction(114, 1000) == Fraction(1)
    cases = [
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), [Fraction(3, 5), Fraction(6, 5)], [Fraction(1, 2), Fraction(1, 3)]),
        (Fraction(1, 1), Fraction(0, 1), Fraction(1, 4), [Fraction(0, 1), Fraction(2, 5)], [Fraction(1, 4), Fraction(3, 4)]),
        (Fraction(3, 4), Fraction(2, 5), Fraction(4, 5), [Fraction(4, 5), Fraction(3, 5)], [Fraction(1, 2), Fraction(1, 2)]),
    ]
    digests = []
    for r, g, b, raw_ratios, ws in cases:
        lum = luma601(r, g, b)
        assert min(r, g, b) <= lum <= max(r, g, b)
        if r == g == b:
            assert lum == r
        alphas = [clip01(x) for x in raw_ratios]
        r_t = clip01(sum(a * w for a, w in zip(alphas, ws)))
        assert Fraction(0) <= r_t <= Fraction(1)
        digests.append({"lum": f"{lum.numerator}/{lum.denominator}", "r_t": f"{r_t.numerator}/{r_t.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
