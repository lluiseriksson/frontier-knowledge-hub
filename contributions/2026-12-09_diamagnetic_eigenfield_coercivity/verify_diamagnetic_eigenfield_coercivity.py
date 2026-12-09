"""Exact-Q verifier for arXiv:2612.11044 (diamagnetic nonpositive current & Sylvester coercivity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_diamagnetic_form(a: Fraction, b: Fraction, d: Fraction, x: Fraction, y: Fraction) -> dict[str, str]:
    assert a > 0 and a * d - b * b >= 0
    # Second-order diamagnetic energy E^(2)[A] = (1/2)*(a*x^2 + 2*b*x*y + d*y^2) >= 0
    q = a * x * x + 2 * b * x * y + d * y * y
    e2 = q / 2
    schur = (a * x + b * y) ** 2 + (a * d - b * b) * y * y
    assert a * q == schur and e2 >= 0
    return {"e2": str(e2), "det": str(a * d - b * b), "schur_num": str(schur)}


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(1, 2), Fraction(3, 2), Fraction(1, 1), Fraction(-1, 2)),
        (Fraction(3, 4), Fraction(3, 4), Fraction(3, 4), Fraction(2, 1), Fraction(-2, 1)),
        (Fraction(5, 2), Fraction(-1, 1), Fraction(2, 1), Fraction(1, 3), Fraction(2, 3)),
    ]
    out = [check_diamagnetic_form(*c) for c in cases]
    assert out[1]["det"] == "0" and out[1]["e2"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
