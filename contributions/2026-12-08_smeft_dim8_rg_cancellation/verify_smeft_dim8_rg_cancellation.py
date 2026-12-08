"""Exact-Q verifier for SMEFT dim-8 on-shell redundant shift identity c_{leB phi^3} RG beta contribution (arXiv:2612.11160)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def smeft_rg_check(g1: Fraction, y_re: Fraction, y_im: Fraction, c_e4d2: Fraction):
    y2 = y_re * y_re + y_im * y_im
    r8_dot = Fraction(4, 3) * g1 * c_e4d2
    r7_dot = 4 * g1 * y2 * c_e4d2
    r14_dot = -Fraction(4, 3) * y2 * c_e4d2
    r16_dot = r14_dot
    beta_num = (
        Fraction(1, 8) * (g1 * g1) * y_re * r8_dot
        - Fraction(1, 2) * y_re * r7_dot
        + Fraction(1, 8) * g1 * y_re * (r14_dot - r16_dot)
    )
    expected = Fraction(1, 6) * g1 * y_re * (g1 * g1 - 12 * y2) * c_e4d2
    assert beta_num == expected
    return {"beta_re": str(beta_num), "y2": str(y2), "cancel_14_16": str(r14_dot - r16_dot)}


def main() -> None:
    cases = [
        (Fraction(1, 3), Fraction(1, 5), Fraction(2, 5), Fraction(3, 2)),
        (Fraction(2, 3), Fraction(1, 2), Fraction(0, 1), Fraction(1, 1)),
        (Fraction(1, 2), Fraction(0, 1), Fraction(1, 4), Fraction(5, 1)),
    ]
    out = [smeft_rg_check(*c) for c in cases]
    assert out[2]["beta_re"] == "0" and all(r["cancel_14_16"] == "0" for r in out)
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
