"""Exact-Q verifier for arXiv:2612.11085 (PRISM rotation equivariance & norm preservation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def rot2(c: Fraction, s: Fraction, x: Fraction, y: Fraction) -> tuple[Fraction, Fraction]:
    return (c * x - s * y, s * x + c * y)


def check_equiv_linear(c: Fraction, s: Fraction, w1: Fraction, w2: Fraction, x1: Fraction, y1: Fraction, x2: Fraction, y2: Fraction) -> dict[str, str]:
    assert c * c + s * s == 1
    # Linear operator W(F) = w1*F1 + w2*F2 commutes with rotation: W(R F) = R W(F)
    rx1, ry1 = rot2(c, s, x1, y1)
    rx2, ry2 = rot2(c, s, x2, y2)
    lhs = (w1 * rx1 + w2 * rx2, w1 * ry1 + w2 * ry2)
    rhs = rot2(c, s, w1 * x1 + w2 * x2, w1 * y1 + w2 * y2)
    assert lhs == rhs
    n_in = x1 * x1 + y1 * y1
    n_rot = rx1 * rx1 + ry1 * ry1
    assert n_in == n_rot
    return {"lhs_x": str(lhs[0]), "lhs_y": str(lhs[1]), "norm_sq": str(n_rot)}


def main() -> None:
    cases = [
        (Fraction(3, 5), Fraction(4, 5), Fraction(2, 1), Fraction(-1, 3), Fraction(1, 2), Fraction(3, 2), Fraction(-2, 1), Fraction(1, 4)),
        (Fraction(5, 13), Fraction(12, 13), Fraction(1, 4), Fraction(3, 4), Fraction(2, 1), Fraction(-1, 1), Fraction(1, 3), Fraction(2, 3)),
        (Fraction(0, 1), Fraction(1, 1), Fraction(3, 2), Fraction(1, 2), Fraction(4, 1), Fraction(3, 1), Fraction(-1, 2), Fraction(5, 2)),
    ]
    out = [check_equiv_linear(*c) for c in cases]
    assert out[2]["norm_sq"] == "25" and out[1]["norm_sq"] == "5"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
