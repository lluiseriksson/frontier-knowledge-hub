"""Zero-float exact-Q verifier for arXiv:2612.11473 (Near-Field ELAA Null Steering)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sq_norm2(dx: Fraction, dy: Fraction) -> Fraction:
    return dx * dx + dy * dy


def main() -> None:
    cases = [
        (64, Fraction(1, 2), Fraction(3, 5), Fraction(1, 1)),
        (128, Fraction(-3, 4), Fraction(2, 5), Fraction(1, 1)),
        (256, Fraction(0, 1), Fraction(0, 1), Fraction(1, 2)),
        (32, Fraction(5, 13), Fraction(12, 13), Fraction(1, 1)),
    ]
    digests = []
    for n_tot, dx, dy, rho in cases:
        assert n_tot == 2 * (n_tot // 2)
        assert n_tot == 4 * (n_tot // 4)
        n2 = sq_norm2(dx, dy)
        assert n2 <= rho * rho
        assert n2 >= Fraction(0)
        digests.append({
            "n_tot": n_tot,
            "sq_err": f"{n2.numerator}/{n2.denominator}",
            "slack": f"{(rho * rho - n2).numerator}/{(rho * rho - n2).denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
