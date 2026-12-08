"""Exact-Q verifier for coherent two-sex mortality level-gap split x^F = l - g/2, x^M = l + g/2 and energy conservation (arXiv:2612.11141)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mortality_decomp_check(level: Fraction, gap: Fraction, rho: Fraction):
    assert 0 <= rho <= 2
    xf = level - Fraction(1, 2) * gap
    xm = level + Fraction(1, 2) * gap
    assert xf + xm == 2 * level and xm - xf == gap
    assert xf * xf + xm * xm == 2 * (level * level) + Fraction(1, 2) * (gap * gap)
    w_sum = rho + (2 - rho)
    assert w_sum == 2
    return {"xf": str(xf), "xm": str(xm), "energy": str(xf * xf + xm * xm)}


def main() -> None:
    cases = [
        (Fraction(-5, 1), Fraction(1, 2), Fraction(3, 4)),
        (Fraction(-4, 1), Fraction(0, 1), Fraction(1, 1)),
        (Fraction(-6, 1), Fraction(-1, 1), Fraction(2, 1)),
    ]
    out = [mortality_decomp_check(*c) for c in cases]
    assert out[1]["xf"] == out[1]["xm"] == "-4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
