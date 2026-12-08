"""Exact-Q verifier for Saturnian CR3BP synodic barycenter positions and reduced inertia (arXiv:2612.11278)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def synodic_check(m1: Fraction, m2: Fraction, d: Fraction):
    mu = m2 / (m1 + m2)
    r1 = mu * d
    r2 = (mu - 1) * d
    bary = m1 * r1 + m2 * r2
    sep = r1 - r2
    inertia = m1 * r1 ** 2 + m2 * r2 ** 2
    reduced_expected = (m1 * m2 / (m1 + m2)) * d ** 2
    assert bary == 0
    assert sep == d
    assert inertia == reduced_expected
    return {"mu": str(mu), "r1": str(r1), "r2": str(r2), "inertia": str(inertia)}


def main() -> None:
    cases = [
        (Fraction(100, 1), Fraction(1, 1), Fraction(1221870, 1)),
        (Fraction(5683, 1), Fraction(135, 1), Fraction(377400, 1)),
        (Fraction(9, 1), Fraction(3, 1), Fraction(16, 5)),
    ]
    out = [synodic_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
