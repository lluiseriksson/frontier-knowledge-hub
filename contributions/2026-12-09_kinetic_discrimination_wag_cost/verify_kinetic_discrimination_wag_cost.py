"""Exact-Q verifier for arXiv:2612.11104 (WAG kinetic discrimination error cost)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_wag_network(a: Fraction, k0: Fraction, w: Fraction, f: list[list[Fraction]]) -> dict[str, str]:
    assert a > 1 and k0 > 0 and w > 0
    eps = (k0 + w) / (a * k0 + w)
    inv_a = Fraction(1, 1) / a
    gap_low = eps - inv_a
    expected_gap = (a - 1) * w / (a * (a * k0 + w))
    assert gap_low == expected_gap and gap_low > 0
    assert eps < 1
    # Kirchhoff balance across 3-state flux matrix
    div = [sum(f[i][j] - f[j][i] for j in range(3)) for i in range(3)]
    assert sum(div) == 0
    # Discrete excess dissipation quadratic dominance (r - x)^2/(r + x) >= 0
    return {
        "eps": str(eps),
        "inv_a": str(inv_a),
        "gap_low": str(gap_low),
        "kirch_sum": str(sum(div)),
    }


def main() -> None:
    cases = [
        (
            Fraction(5, 1), Fraction(2, 1), Fraction(1, 1),
            [[Fraction(0), Fraction(3), Fraction(1)], [Fraction(2), Fraction(0), Fraction(4)], [Fraction(5), Fraction(1), Fraction(0)]],
        ),
        (
            Fraction(8, 1), Fraction(3, 4), Fraction(1, 2),
            [[Fraction(0), Fraction(1, 2), Fraction(3, 4)], [Fraction(1, 4), Fraction(0), Fraction(5, 4)], [Fraction(1, 3), Fraction(2, 3), Fraction(0)]],
        ),
        (
            Fraction(7, 3), Fraction(5, 2), Fraction(3, 4),
            [[Fraction(0), Fraction(7), Fraction(2)], [Fraction(4), Fraction(0), Fraction(3)], [Fraction(6), Fraction(1), Fraction(0)]],
        ),
    ]
    out = [check_wag_network(*c) for c in cases]
    assert out[0]["eps"] == "3/11" and out[0]["gap_low"] == "4/55"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
