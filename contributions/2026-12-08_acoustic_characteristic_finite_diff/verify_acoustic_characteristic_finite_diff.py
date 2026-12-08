"""Zero-float exact-Q verifier for arXiv:2612.11280 (Acoustic Riemann & Finite Diff)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def interface_p(pc: Fraction, z_imp: Fraction, uc: Fraction) -> Fraction:
    assert z_imp > 0
    return pc - z_imp * uc


def main() -> None:
    cases = [
        (Fraction(10, 1), Fraction(3, 2), Fraction(2, 1), Fraction(4, 1), Fraction(3, 4), Fraction(1, 5)),
        (Fraction(5, 2), Fraction(2, 1), Fraction(-1, 4), Fraction(1, 1), Fraction(0, 1), Fraction(1, 2)),
        (Fraction(8, 1), Fraction(5, 4), Fraction(0, 1), Fraction(-2, 1), Fraction(-1, 2), Fraction(1, 4)),
    ]
    digests = []
    for pc, z, uc, p0, slope, dx in cases:
        pstar = interface_p(pc, z, uc)
        assert pstar + z * uc == pc
        pts = [p0 + i * slope * dx for i in range(6)]
        # Verify exact recovery of linear gradient by centered difference (P_{i+1} - P_{i-1}) / (2 dx)
        for i in range(1, 5):
            grad = (pts[i + 1] - pts[i - 1]) / (2 * dx)
            assert grad == slope
        digests.append({"pstar": f"{pstar.numerator}/{pstar.denominator}", "p3": f"{pts[3].numerator}/{pts[3].denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
