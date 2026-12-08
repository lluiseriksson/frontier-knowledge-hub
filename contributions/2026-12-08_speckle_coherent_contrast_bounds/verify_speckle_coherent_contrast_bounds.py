"""Zero-float exact-Q verifier for arXiv:2612.11380 (Coherent vs Incoherent Speckle)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def transport_two_point(a1: Fraction, a2: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    j_incoh = a1 * a1 + a2 * a2
    j_coh = (a1 + a2) ** 2
    cross = 2 * a1 * a2
    assert j_coh == j_incoh + cross
    assert Fraction(0) <= j_coh <= 2 * j_incoh
    return j_incoh, j_coh, cross


def main() -> None:
    cases = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(1, 2), Fraction(-1, 2)),
        (Fraction(2, 3), Fraction(1, 3)),
        (Fraction(5, 4), Fraction(0, 1)),
    ]
    digests = []
    for a1, a2 in cases:
        ji, jc, cr = transport_two_point(a1, a2)
        digests.append({
            "j_incoh": f"{ji.numerator}/{ji.denominator}",
            "j_coh": f"{jc.numerator}/{jc.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
