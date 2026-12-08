"""Exact-Q verifier for Kovacs GLE Laplace susceptibility bound 0 < chi(s) <= 1/k and impulse balance (arXiv:2612.11231)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gle_check(k: Fraction, gamma: Fraction, s: Fraction, ks_mem: Fraction, f1: Fraction, t1: Fraction, f2: Fraction, tw: Fraction):
    denom = k + gamma * s + s * ks_mem
    chi = Fraction(1) / denom
    assert 0 < chi <= Fraction(1) / k
    impulse = f1 * t1 - f2 * tw
    return {"denom": str(denom), "chi": str(chi), "impulse": str(impulse)}


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(3, 5), Fraction(5, 2), Fraction(4, 5), Fraction(10, 1), Fraction(3, 1), Fraction(15, 1), Fraction(2, 1)),
        (Fraction(4, 1), Fraction(1, 2), Fraction(0, 1), Fraction(3, 1), Fraction(6, 1), Fraction(1, 2), Fraction(2, 1), Fraction(1, 1)),
        (Fraction(3, 2), Fraction(1, 1), Fraction(2, 1), Fraction(0, 1), Fraction(8, 1), Fraction(1, 4), Fraction(1, 1), Fraction(1, 2)),
    ]
    out = [gle_check(*c) for c in cases]
    assert out[0]["impulse"] == "0" and out[1]["chi"] == "1/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
