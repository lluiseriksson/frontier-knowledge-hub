"""Exact-Q verifier for visible-hidden NED coupled invariant W = X + Y + alpha*Z with X=u^2, Y=v^2, Z=u*v, |alpha|<=2 (arXiv:2612.11131)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ned_invariant_check(u: Fraction, v: Fraction, alpha: Fraction, gamma: Fraction, eps: Fraction):
    assert -2 <= alpha <= 2 and gamma >= 0
    x = u * u
    y = v * v
    z = u * v
    w = x + y + alpha * z
    assert 4 * w == (2 * u + alpha * v) ** 2 + (4 - alpha * alpha) * (v * v)
    assert w >= 0
    l_g = -(w / (4 * (1 + gamma * w))) - (eps * gamma * x * y) / (4 * ((1 + gamma * w) ** 3))
    return {"w": str(w), "l_g": str(l_g), "disc_4w": str(4 * w)}


def main() -> None:
    cases = [
        (Fraction(3, 1), Fraction(4, 1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 10)),
        (Fraction(2, 1), Fraction(-2, 1), Fraction(2, 1), Fraction(1, 2), Fraction(0, 1)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(-1, 1), Fraction(0, 1), Fraction(1, 1)),
    ]
    out = [ned_invariant_check(*c) for c in cases]
    assert out[1]["w"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
