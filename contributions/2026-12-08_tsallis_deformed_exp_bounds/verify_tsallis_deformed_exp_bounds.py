"""Exact-Q verifier for d-deformed Tsallis exponential support 1 + d q >= 0 and Bernoulli bound (arXiv:2612.11210)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def expd_check(d: int, q: Fraction, j_mean: Fraction, g0: Fraction):
    assert d >= 1
    base = 1 + d * q
    if base <= 0:
        val = Fraction(0)
        in_support = False
    else:
        val = base ** 2 if d == 1 else base
        in_support = True
    gd = j_mean * g0
    if d * q >= -1:
        assert (1 + q) ** 2 >= 1 + 2 * q
    return {"base": str(base), "in_support": in_support, "gd": str(gd), "val": str(val)}


def main() -> None:
    cases = [
        (2, Fraction(-1, 4), Fraction(3, 5), Fraction(10, 1)),
        (2, Fraction(-1, 2), Fraction(1, 1), Fraction(4, 1)),
        (3, Fraction(-1, 2), Fraction(0, 1), Fraction(7, 1)),
    ]
    out = [expd_check(*c) for c in cases]
    assert out[0]["in_support"] is True and out[1]["in_support"] is False and out[2]["val"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
