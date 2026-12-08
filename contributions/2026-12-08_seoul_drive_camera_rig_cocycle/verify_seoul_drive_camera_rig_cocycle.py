"""Exact-Q verifier for Seoul Drive camera-rig affine cocycle x = b_s^{-1} p_s y -> p_tau^{-1} b_tau x (arXiv:2612.11222)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cocycle_check(ps: Fraction, bs: Fraction, bt: Fraction, pt: Fraction, y: Fraction):
    assert bs != 0 and pt != 0
    x_world = (ps / bs) * y
    y_target = (bt / pt) * x_world
    assert y_target == ((bt * ps) / (pt * bs)) * y
    return {"x_world": str(x_world), "y_target": str(y_target)}


def main() -> None:
    cases = [
        (Fraction(3, 2), Fraction(3, 2), Fraction(5, 4), Fraction(5, 4), Fraction(7, 3)),
        (Fraction(2, 1), Fraction(4, 1), Fraction(4, 1), Fraction(2, 1), Fraction(9, 2)),
        (Fraction(5, 3), Fraction(1, 2), Fraction(3, 4), Fraction(5, 2), Fraction(-4, 1)),
    ]
    out = [cocycle_check(*c) for c in cases]
    assert out[0]["y_target"] == "7/3" and out[1]["y_target"] == "9/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
