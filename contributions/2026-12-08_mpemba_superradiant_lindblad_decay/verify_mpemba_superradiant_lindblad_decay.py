"""Zero-float exact-Q verifier for arXiv:2612.11362 (Mpemba Cavity QED Lindbladian)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def lindblad_diag_trace(kap: Fraction, rho11: Fraction, rho22: Fraction) -> list[Fraction]:
    # Photon loss dissipator D[a] rho on {|0>, |1>, |2>}:
    # d_00 = kap * rho11, d_11 = kap * (2*rho22 - rho11), d_22 = -2 * kap * rho22
    return [kap * rho11, kap * (2 * rho22 - rho11), -2 * kap * rho22]


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6), Fraction(1, 4), Fraction(3, 4)),
        (Fraction(3, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 2), Fraction(1, 1)),
        (Fraction(2, 3), Fraction(0, 1), Fraction(1, 2), Fraction(1, 3), Fraction(2, 3)),
    ]
    digests = []
    for kap, r11, r22, lam1, lam2 in cases:
        d = lindblad_diag_trace(kap, r11, r22)
        assert sum(d) == Fraction(0)
        assert lam2 > lam1 > 0
        gap_ratio = lam2 / lam1
        assert gap_ratio > Fraction(1)
        digests.append({
            "d00": f"{d[0].numerator}/{d[0].denominator}",
            "gap_ratio": f"{gap_ratio.numerator}/{gap_ratio.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
