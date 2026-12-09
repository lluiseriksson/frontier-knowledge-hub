"""Exact-Q verifier for arXiv:2612.11086 (classifier-free guidance affine combination & EDM residual)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_cfg_guidance(d0: Fraction, dc: Fraction, s1: Fraction, s2: Fraction, target: Fraction) -> dict[str, str]:
    g1 = (1 - s1) * d0 + s1 * dc
    g2 = (1 - s2) * d0 + s2 * dc
    assert g1 == d0 + s1 * (dc - d0)
    assert g2 - g1 == (s2 - s1) * (dc - d0)
    if 0 <= s1 <= 1:
        assert min(d0, dc) <= g1 <= max(d0, dc)
    err_diff = (g1 - target) ** 2 - (d0 - target) ** 2
    delta = s1 * (dc - d0)
    assert err_diff == delta * (delta + 2 * (d0 - target))
    return {"g1": str(g1), "g2": str(g2), "err_diff": str(err_diff)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(3, 2), Fraction(1, 2), Fraction(3, 2), Fraction(1, 1)),
        (Fraction(0, 1), Fraction(4, 3), Fraction(3, 4), Fraction(5, 4), Fraction(1, 1)),
        (Fraction(2, 1), Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(3, 2)),
    ]
    out = [check_cfg_guidance(*c) for c in cases]
    assert out[0]["g1"] == "1" and out[0]["g2"] == "2" and out[0]["err_diff"] == "-1/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
