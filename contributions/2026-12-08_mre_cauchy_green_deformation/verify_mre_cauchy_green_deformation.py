"""Exact-Q verifier for finite-strain Cauchy-Green tensor C = F^T F and pushforward duality (arXiv:2612.11261)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mre_check(a: Fraction, b: Fraction, c: Fraction, d: Fraction, h1: Fraction, h2: Fraction):
    det_f = a * d - b * c
    assert det_f > 0
    c11 = a * a + c * c
    c12 = a * b + c * d
    c22 = b * b + d * d
    det_c = c11 * c22 - c12 * c12
    assert det_c == det_f * det_f
    # F^{-T} H = (1/det_f) * [d*h1 - c*h2, -b*h1 + a*h2]
    hs1 = (d * h1 - c * h2) / det_f
    hs2 = (-b * h1 + a * h2) / det_f
    # Pull-back check: F^T h_sp == H
    pb1 = a * hs1 + c * hs2
    pb2 = b * hs1 + d * hs2
    assert pb1 == h1 and pb2 == h2
    return {"det_f": str(det_f), "det_c": str(det_c), "trace_c": str(c11 + c22), "pullback_ok": True}


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(1, 2), Fraction(0, 1), Fraction(3, 4), Fraction(5, 1), Fraction(-2, 1)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(1, 1), Fraction(3, 2), Fraction(4, 3)),
        (Fraction(5, 4), Fraction(-1, 3), Fraction(1, 2), Fraction(6, 5), Fraction(-1, 1), Fraction(7, 2)),
    ]
    out = [mre_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
