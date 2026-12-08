"""Exact-Q verifier for Landy-Szalay two-point estimator DD - 2DR + RR Poisson baseline cancellation (arXiv:2612.11253)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ls_check(dd: Fraction, dr: Fraction, rr: Fraction):
    xi = (dd - 2 * dr + rr) / rr
    shifted_one = (dd - 2 * dr + 2 * rr) / rr
    assert shifted_one == xi + 1
    return {"xi": str(xi), "xi_plus_one": str(shifted_one)}


def ls_separable_check(d: Fraction, r: Fraction):
    dd, dr, rr = d * d, d * r, r * r
    res = ls_check(dd, dr, rr)
    expected = ((d - r) ** 2) / rr
    assert Fraction(res["xi"]) == expected
    assert expected >= 0
    return res


def main() -> None:
    cases = [
        (Fraction(12), Fraction(10)),
        (Fraction(7), Fraction(7)),
        (Fraction(5), Fraction(9)),
    ]
    out = [ls_separable_check(*c) for c in cases]
    assert out[1]["xi"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
