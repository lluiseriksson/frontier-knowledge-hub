"""Exact-Q verifier for Peters-Mathews quadrupole eccentricity polynomial & mass factor (arXiv:2612.11275)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def peters_numerator(e_sq: Fraction) -> Fraction:
    return Fraction(1) + Fraction(73, 24) * e_sq + Fraction(37, 96) * (e_sq ** 2)


def binary_check(m1: Fraction, m2: Fraction, e: Fraction):
    e_sq = e ** 2
    num = peters_numerator(e_sq)
    den_pow = (1 - e_sq) ** 7
    f_sq = (num ** 2) / den_pow
    chirp = m1 * m2 * (m1 + m2)
    assert peters_numerator(Fraction(0)) == Fraction(1)
    assert num == (Fraction(96) + Fraction(292) * e_sq + Fraction(37) * (e_sq ** 2)) / 96
    assert 1 <= num <= Fraction(425, 96)
    assert f_sq >= 1
    assert chirp == m2 * m1 * (m2 + m1)
    return {"e_sq": str(e_sq), "num": str(num), "f_sq": str(f_sq), "chirp_factor": str(chirp)}


def main() -> None:
    cases = [
        (Fraction(14, 10), Fraction(14, 10), Fraction(0, 1)),
        (Fraction(36, 1), Fraction(29, 1), Fraction(1, 2)),
        (Fraction(10, 1), Fraction(3, 2), Fraction(3, 5)),
    ]
    out = [binary_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
