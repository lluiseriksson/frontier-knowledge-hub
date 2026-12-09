"""Exact-Q verifier for arXiv:2612.11090 (wideband pulsar cold-plasma dispersion delay law)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_dm_delay(k_dm: Fraction, delta_dm: Fraction, period: Fraction, nu_lo: Fraction, nu_mid: Fraction, nu_hi: Fraction) -> dict[str, str]:
    assert period > 0 and 0 < nu_lo < nu_mid < nu_hi
    c = k_dm * delta_dm / period
    d_lo_mid = c * (1 / (nu_lo * nu_lo) - 1 / (nu_mid * nu_mid))
    d_mid_hi = c * (1 / (nu_mid * nu_mid) - 1 / (nu_hi * nu_hi))
    d_lo_hi = c * (1 / (nu_lo * nu_lo) - 1 / (nu_hi * nu_hi))
    assert d_lo_mid + d_mid_hi == d_lo_hi
    factored = c * (nu_hi - nu_lo) * (nu_hi + nu_lo) / (nu_lo * nu_lo * nu_hi * nu_hi)
    assert d_lo_hi == factored
    if delta_dm > 0 and k_dm > 0:
        assert d_lo_hi > 0
    return {"d_lo_mid": str(d_lo_mid), "d_mid_hi": str(d_mid_hi), "d_lo_hi": str(d_lo_hi)}


def main() -> None:
    cases = [
        (Fraction(4149, 1), Fraction(1, 2), Fraction(1, 1), Fraction(704, 1), Fraction(1408, 1), Fraction(2816, 1)),
        (Fraction(4149, 1), Fraction(2, 5), Fraction(1, 2), Fraction(1000, 1), Fraction(2000, 1), Fraction(4000, 1)),
        (Fraction(1000, 1), Fraction(-3, 4), Fraction(2, 1), Fraction(800, 1), Fraction(1600, 1), Fraction(3200, 1)),
    ]
    out = [check_dm_delay(*c) for c in cases]
    assert Fraction(out[1]["d_lo_mid"]) == Fraction(4149 * 4, 5 * 1) * Fraction(3, 4000000)
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
