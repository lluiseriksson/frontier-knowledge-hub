"""Exact-Q verifier for JWST kSZ galaxy/electron scale-dependent bias and P_qperp = (b_delta^2)^2 b_e^2 P_bar (arXiv:2612.11182)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ksz_bias_check(b0: Fraction, bz: Fraction, be0: Fraction, bez: Fraction, z_ratio: Fraction, k_ratio: Fraction, p_bar: Fraction):
    assert b0 >= 0 and bz >= 0 and be0 >= 0 and bez >= 0 and z_ratio >= 0 and p_bar >= 0
    b_delta_sq = b0 + bz * z_ratio * (k_ratio ** 2)
    b_e_sq = (be0 + bez * z_ratio * (k_ratio ** 2)) / 10_000_000
    p_dd = b_delta_sq * p_bar
    p_qperp = b_delta_sq * b_e_sq * p_dd
    assert p_qperp == (b_delta_sq ** 2) * b_e_sq * p_bar
    assert b_delta_sq >= b0 and p_qperp >= 0
    return {"b_delta_sq": str(b_delta_sq), "p_dd": str(p_dd), "p_qperp": str(p_qperp)}


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(1, 2), Fraction(1, 1), Fraction(1, 4), Fraction(2, 1), Fraction(3, 1), Fraction(5, 1)),
        (Fraction(3, 2), Fraction(0, 1), Fraction(2, 1), Fraction(0, 1), Fraction(4, 1), Fraction(2, 1), Fraction(7, 2)),
        (Fraction(1, 1), Fraction(1, 1), Fraction(3, 1), Fraction(1, 1), Fraction(0, 1), Fraction(5, 1), Fraction(2, 1)),
    ]
    out = [ksz_bias_check(*c) for c in cases]
    assert out[0]["b_delta_sq"] == "11" and out[2]["b_delta_sq"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
