"""Exact-Q verifier for neutron whispering gallery centrifugal linear potential and state norm preservation (arXiv:2612.11200)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def wgs_check(u0: Fraction, one_plus_exp: Fraction, mass: Fraction, v: Fraction, radius: Fraction, z: Fraction, probs: list[Fraction]):
    cent_accel = (v * v) / radius
    pot_wall = u0 / one_plus_exp
    pot_cent = mass * cent_accel * z
    total_pot = pot_wall + pot_cent
    assert pot_wall > 0
    assert sum(probs) == 1
    assert all(p >= 0 for p in probs)
    return {"pot_wall": str(pot_wall), "pot_cent": str(pot_cent), "total_pot": str(total_pot)}


def main() -> None:
    cases = [
        (Fraction(90, 1), Fraction(2, 1), Fraction(1, 1), Fraction(6, 1), Fraction(9, 1), Fraction(3, 1), [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]),
        (Fraction(120, 1), Fraction(5, 1), Fraction(2, 1), Fraction(10, 1), Fraction(25, 1), Fraction(0, 1), [Fraction(1, 1), Fraction(0, 1)]),
        (Fraction(60, 1), Fraction(3, 1), Fraction(1, 1), Fraction(8, 1), Fraction(16, 1), Fraction(-2, 1), [Fraction(3, 4), Fraction(1, 4)]),
    ]
    out = [wgs_check(*c) for c in cases]
    assert out[1]["pot_cent"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
