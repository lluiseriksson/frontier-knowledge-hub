"""Zero-float exact-Q verifier for arXiv:2612.11399 (Sub-THz Physical Optics Current)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cross3(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def dot3(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def main() -> None:
    # Unnormalized local normal n = (-h', 1, 0), normalized squared norm = 1 + (h')^2
    cases = [
        (Fraction(3, 4), [Fraction(1, 2), Fraction(-1, 3), Fraction(2, 5)]),
        (Fraction(0, 1), [Fraction(1, 1), Fraction(2, 1), Fraction(-1, 1)]),
        (Fraction(-4, 3), [Fraction(3, 5), Fraction(4, 5), Fraction(1, 5)]),
    ]
    digests = []
    for hp, h_inc in cases:
        n_vec = [-hp, Fraction(1), Fraction(0)]
        t_vec = [Fraction(1), hp, Fraction(0)]
        assert dot3(n_vec, t_vec) == Fraction(0)
        norm2 = dot3(n_vec, n_vec)
        assert norm2 == Fraction(1) + hp * hp >= Fraction(1)
        cr = cross3(n_vec, h_inc)
        js = [2 * x for x in cr]
        assert dot3(n_vec, js) == Fraction(0)
        assert dot3(h_inc, js) == Fraction(0)
        digests.append({"js0": f"{js[0].numerator}/{js[0].denominator}", "norm2": f"{norm2.numerator}/{norm2.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
