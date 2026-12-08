"""Zero-float exact-Q verifier for arXiv:2612.11331 (Schwarzian Derivative & Saddle)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mobius_schwarzian_at(alpha: Fraction, beta: Fraction, gamma: Fraction, delta: Fraction, u: Fraction) -> Fraction:
    det = alpha * delta - beta * gamma
    den = gamma * u + delta
    assert det != 0 and den != 0
    # First, second, and third derivatives of Mobius F(u):
    fp = det / (den ** 2)
    fpp = -2 * gamma * det / (den ** 3)
    fppp = 6 * gamma * gamma * det / (den ** 4)
    return (fppp / fp) - Fraction(3, 2) * ((fpp / fp) ** 2)


def main() -> None:
    cases = [
        (Fraction(2), Fraction(1), Fraction(1), Fraction(3), Fraction(1, 2), Fraction(3, 2)),
        (Fraction(1), Fraction(-2), Fraction(3), Fraction(4), Fraction(2, 3), Fraction(4, 5)),
        (Fraction(5), Fraction(0), Fraction(1), Fraction(2), Fraction(1, 1), Fraction(1, 1)),
    ]
    digests = []
    for al, be, ga, de, u, a in cases:
        sch = mobius_schwarzian_at(al, be, ga, de, u)
        assert sch == Fraction(0)
        ca = (a + Fraction(1) / a) / 2
        assert ca >= Fraction(1)
        assert (1 + ca) ** 2 >= Fraction(4)
        digests.append({
            "sch": str(sch),
            "ca": f"{ca.numerator}/{ca.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
