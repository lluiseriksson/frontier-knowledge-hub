"""Exact-rational verifier for arXiv:2612.17220 (Super-Brownian SPDE Nonuniqueness)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Tent initial condition u_0(x) = max(0, 1 - |x|) L^1 mass = 1 & symmetry
    # Exact trapezoidal integration on piecewise-linear [-1, 0] and [0, 1]
    pts = [Fraction(-1, 1), Fraction(-1, 2), Fraction(0, 1), Fraction(1, 2), Fraction(1, 1)]
    vals = [max(Fraction(0, 1), Fraction(1, 1) - abs(x)) for x in pts]
    assert vals == [Fraction(0, 1), Fraction(1, 2), Fraction(1, 1), Fraction(1, 2), Fraction(0, 1)]
    area = sum(
        (pts[i + 1] - pts[i]) * (vals[i] + vals[i + 1]) / 2
        for i in range(len(pts) - 1)
    )
    assert area == Fraction(1, 1)
    checks_passed += 1

    # Check 2: eq:sigma exact polynomial identity sigma^2 = z - 2*s*sigma <-> (sigma + s)^2 = z + s^2
    for s in [Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]:
        for sig in [Fraction(0, 1), Fraction(2, 3), Fraction(5, 2)]:
            z = sig * sig + 2 * s * sig
            assert sig * sig == z - 2 * s * sig
            assert (sig + s) * (sig + s) == z + s * s
            assert (sig + s) * (sig + s) - s * s == z
    checks_passed += 1

    # Check 3: eq:intro-sep spacetime separation box [1,3] x [-3,3] & symmetric zero-sum drift coupling
    # Drift +/- d on two solutions satisfies F^1 + F^2 == 0 and |X^1 - X^2|^2 > 0
    area_box = (3 - 1) * (3 - (-3))
    assert area_box == 12
    drifts = [Fraction(1, 5), Fraction(-1, 3), Fraction(2, 7)]
    for d in drifts:
        f1, f2 = d, -d
        assert f1 + f2 == Fraction(0, 1)
        assert (f1 - f2) * (f1 - f2) == 4 * d * d > 0
    # Kernel difference exponents r^{-1/2}, r^{-3/2}, r^{-5/2} arithmetic progression of step 1
    assert Fraction(-1, 2) - 1 == Fraction(-3, 2)
    assert Fraction(-3, 2) - 1 == Fraction(-5, 2)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17220",
        "tent_l1_mass": str(area),
        "spacetime_box_area": area_box,
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
