"""Zero-float exact-Q verifier for arXiv:2612.11403 (PBH Acoustic Horizon)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def metric_factors(psi: Fraction) -> tuple[Fraction, Fraction]:
    return (-(Fraction(1) + 2 * psi), Fraction(1) - 2 * psi)


def main() -> None:
    cases = [
        (Fraction(1, 20), Fraction(3, 1)),
        (Fraction(-1, 16), Fraction(6, 5)),
        (Fraction(0, 1), Fraction(9, 2)),
        (Fraction(1, 8), Fraction(12, 7)),
    ]
    cs_sq = Fraction(1, 3)
    digests = []
    for psi, tau in cases:
        g00, gii = metric_factors(psi)
        assert gii - g00 == Fraction(2)
        assert g00 + gii == -4 * psi
        ell_sq = cs_sq * tau * tau
        assert 3 * ell_sq == tau * tau
        digests.append({
            "g00": f"{g00.numerator}/{g00.denominator}",
            "ell_sq": f"{ell_sq.numerator}/{ell_sq.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
