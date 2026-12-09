"""Exact-Q verifier for arXiv:2612.11036 (Weizsacker-Williams photon flux x*(1-x) <= 1/4)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_ww_flux(x: Fraction, z: Fraction, alpha: Fraction, m_n: Fraction, b: Fraction) -> dict[str, str]:
    assert Fraction(0, 1) < x < Fraction(1, 1) and z >= 1 and alpha > 0 and m_n > 0 and b > 0
    poly = x * (1 - x)
    quarter = Fraction(1, 4)
    gap = quarter - poly
    assert gap == (x - Fraction(1, 2)) ** 2 and gap >= 0
    assert poly <= quarter
    # Pointlike EPA factor exact symmetry x <-> 1 - x
    assert poly == (1 - x) * x
    prefac = z * z * alpha * m_n * m_n
    return {"poly": str(poly), "gap": str(gap), "prefac": str(prefac)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(82, 1), Fraction(1, 137), Fraction(1, 1), Fraction(2, 1)),
        (Fraction(1, 4), Fraction(82, 1), Fraction(1, 137), Fraction(1, 1), Fraction(3, 1)),
        (Fraction(1, 10), Fraction(20, 1), Fraction(1, 137), Fraction(1, 1), Fraction(5, 1)),
    ]
    out = [check_ww_flux(*c) for c in cases]
    assert out[0]["poly"] == "1/4" and out[0]["gap"] == "0"
    assert out[1]["poly"] == "3/16" and out[1]["gap"] == "1/16"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
