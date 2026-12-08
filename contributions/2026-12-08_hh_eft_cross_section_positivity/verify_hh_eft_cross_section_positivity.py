"""Exact-Q verifier for di-Higgs HEFT cross-section quadratic completion and chi^2 goodness-of-fit (arXiv:2612.11206)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def hh_check(a1: Fraction, a6: Fraction, a2: Fraction, ct: Fraction, ctt: Fraction, sigma_obs: Fraction, err: Fraction):
    u = ct * ct
    v = ctt
    assert a1 > 0 and 4 * a1 * a2 >= a6 * a6
    sigma_2c = a1 * u * u + a6 * u * v + a2 * v * v
    assert 4 * a1 * sigma_2c == (2 * a1 * u + a6 * v) ** 2 + (4 * a1 * a2 - a6 * a6) * (v ** 2)
    assert sigma_2c >= 0
    chi2 = ((sigma_obs - sigma_2c) ** 2) / (err ** 2)
    assert chi2 >= 0
    return {"sigma_2c": str(sigma_2c), "chi2": str(chi2)}


def main() -> None:
    cases = [
        (Fraction(62, 1), Fraction(-24, 1), Fraction(10, 1), Fraction(1, 1), Fraction(0, 1), Fraction(62, 1), Fraction(2, 1)),
        (Fraction(62, 1), Fraction(-24, 1), Fraction(10, 1), Fraction(1, 1), Fraction(6, 5), Fraction(50, 1), Fraction(5, 2)),
        (Fraction(4, 1), Fraction(-4, 1), Fraction(1, 1), Fraction(1, 2), Fraction(1, 2), Fraction(1, 1), Fraction(1, 1)),
    ]
    out = [hh_check(*c) for c in cases]
    assert out[0]["chi2"] == "0" and out[2]["sigma_2c"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
