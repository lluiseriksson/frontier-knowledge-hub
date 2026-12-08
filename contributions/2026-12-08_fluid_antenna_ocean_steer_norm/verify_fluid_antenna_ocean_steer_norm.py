"""Zero-float exact-Q verifier for arXiv:2612.11347 (Fluid Antenna Steering Norm)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def steer_vec(c_xi: Fraction, s_xi: Fraction, c_psi: Fraction, s_psi: Fraction) -> list[Fraction]:
    assert c_xi * c_xi + s_xi * s_xi == Fraction(1)
    assert c_psi * c_psi + s_psi * s_psi == Fraction(1)
    v = [c_xi * c_psi, c_xi * s_psi, s_xi]
    assert sum(x * x for x in v) == Fraction(1)
    return v


def main() -> None:
    cases = [
        (Fraction(3, 5), Fraction(4, 5), Fraction(5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17), Fraction(4, 5), Fraction(-3, 5)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(7, 25), Fraction(24, 25)),
    ]
    digests = []
    for cx, sx, cp, sp in cases:
        v = steer_vec(cx, sx, cp, sp)
        dot_self = sum(x * x for x in v)
        assert dot_self == Fraction(1)
        digests.append({"e0": f"{v[0].numerator}/{v[0].denominator}", "norm2": f"{dot_self.numerator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
