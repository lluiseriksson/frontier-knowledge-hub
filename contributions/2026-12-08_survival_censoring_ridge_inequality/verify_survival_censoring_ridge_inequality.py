"""Exact-Q verifier for MNAR survival analysis cohort weights and PD ridge dominance (arXiv:2612.11229)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def survival_check(w2: Fraction, r2: Fraction, w4: Fraction, r4: Fraction, z: Fraction, d: Fraction):
    recorded_neg = w2 * r2 + w4 * r4
    unrecorded_neg = w2 * (1 - r2) + w4 * (1 - r4)
    assert recorded_neg + unrecorded_neg == w2 + w4
    assert 0 <= recorded_neg <= w2 + w4
    ridge_gap = Fraction(1) / z - Fraction(1) / (z + d)
    assert ridge_gap == d / (z * (z + d))
    assert ridge_gap >= 0
    return {"total_neg": str(w2 + w4), "recorded_neg": str(recorded_neg), "ridge_gap": str(ridge_gap)}


def main() -> None:
    cases = [
        (Fraction(12), Fraction(3, 4), Fraction(8), Fraction(1, 2), Fraction(3, 2), Fraction(5, 4)),
        (Fraction(5), Fraction(1), Fraction(10), Fraction(1), Fraction(2), Fraction(0)),
        (Fraction(7, 2), Fraction(0), Fraction(9, 2), Fraction(2, 3), Fraction(4), Fraction(6)),
    ]
    out = [survival_check(*c) for c in cases]
    assert out[1]["ridge_gap"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
