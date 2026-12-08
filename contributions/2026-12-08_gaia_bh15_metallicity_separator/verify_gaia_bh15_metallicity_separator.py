"""Zero-float exact rational verification for arXiv:2612.11680 (Gaia BH15)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def alpha_sep(mh: Fraction) -> Fraction:
    if mh < Fraction(-3, 10):
        return Fraction(15, 100)
    if mh > Fraction(12, 100):
        return Fraction(5, 100)
    return Fraction(15, 100) - Fraction(238, 1000) * (mh + Fraction(3, 10))


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    grid = [
        Fraction(-1), Fraction(-3, 10), Fraction(-2, 10),
        Fraction(0), Fraction(12, 100), Fraction(1201, 10000), Fraction(1, 2),
    ]
    prev = Fraction(1)
    for mh in grid:
        val = alpha_sep(mh)
        assert Fraction(5, 100) <= val <= Fraction(15, 100)
        assert val <= prev
        prev = val
        checks += 1
        certs.append({"mh": str(mh), "sep": str(val)})

    assert alpha_sep(Fraction(-3, 10)) == Fraction(15, 100)
    assert alpha_sep(Fraction(12, 100)) == Fraction(15, 100) - Fraction(238, 1000) * Fraction(42, 100)
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
