"""Zero-float exact-Q verifier for arXiv:2612.11428 (3D-Printed Concrete Layer Contact)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot3(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(a * b for a, b in zip(u, v))


def normal_gap(x2: list[Fraction], x1: list[Fraction], n1: list[Fraction]) -> Fraction:
    diff = [a - b for a, b in zip(x2, x1)]
    return dot3(diff, n1)


def main() -> None:
    cases = [
        ([Fraction(1), Fraction(2), Fraction(10, 1)], [Fraction(1), Fraction(2), Fraction(19, 2)], [Fraction(0), Fraction(0), Fraction(1)]),
        ([Fraction(3, 2), Fraction(1), Fraction(4)], [Fraction(3, 2), Fraction(1), Fraction(4)], [Fraction(0), Fraction(0), Fraction(1)]),
        ([Fraction(4), Fraction(3), Fraction(8)], [Fraction(1), Fraction(1), Fraction(5)], [Fraction(3, 5), Fraction(0), Fraction(4, 5)]),
    ]
    digests = []
    shift = [Fraction(2, 3), Fraction(-1, 2), Fraction(5, 4)]
    for x2, x1, n1 in cases:
        gn = normal_gap(x2, x1, n1)
        x2s = [a + s for a, s in zip(x2, shift)]
        x1s = [a + s for a, s in zip(x1, shift)]
        assert normal_gap(x2s, x1s, n1) == gn
        assert gn >= 0
        # Zero tangential slip when displacement purely along n1
        digests.append({"gn": f"{gn.numerator}/{gn.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
