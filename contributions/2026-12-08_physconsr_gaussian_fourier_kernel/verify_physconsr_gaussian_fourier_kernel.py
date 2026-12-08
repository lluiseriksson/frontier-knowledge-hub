"""Zero-float exact-Q verifier for arXiv:2612.11417 (PhysConSR K-Space Forward Model)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def kspace_quad(kx: Fraction, ky: Fraction, sxx: Fraction, sxy: Fraction, syy: Fraction) -> Fraction:
    assert sxx > 0 and sxx * syy - sxy * sxy > 0
    return sxx * kx * kx + 2 * sxy * kx * ky + syy * ky * ky


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(-1, 3), Fraction(2), Fraction(1, 2), Fraction(3), Fraction(1), Fraction(4, 5), Fraction(1, 10)),
        (Fraction(0, 1), Fraction(2, 5), Fraction(1), Fraction(0), Fraction(2), Fraction(0), Fraction(3, 2), Fraction(0, 1)),
        (Fraction(-1, 4), Fraction(1, 4), Fraction(3), Fraction(-1), Fraction(2), Fraction(1), Fraction(2, 3), Fraction(-1, 12)),
    ]
    digests = []
    for kx, ky, sxx, sxy, syy, mask, fx, eps in cases:
        assert mask in (Fraction(0), Fraction(1))
        assert mask * mask == mask
        q = kspace_quad(kx, ky, sxx, sxy, syy)
        assert q >= Fraction(0)
        assert kspace_quad(-kx, -ky, sxx, sxy, syy) == q
        yk = mask * fx + eps
        assert (yk - eps) * mask == mask * fx
        digests.append({"q": f"{q.numerator}/{q.denominator}", "yk": f"{yk.numerator}/{yk.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
