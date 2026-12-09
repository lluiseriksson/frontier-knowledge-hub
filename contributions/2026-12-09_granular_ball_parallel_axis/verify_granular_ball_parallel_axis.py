"""Exact-Q verifier for arXiv:2612.11072 (granular ball parallel-axis scatter & ED density weight)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_granular_ball(pts: list[Fraction], x_ref: Fraction, dist: Fraction, beta: Fraction, s_deg: Fraction) -> dict[str, str]:
    n = len(pts)
    assert n >= 2 and beta >= 0 and Fraction(0, 1) <= s_deg <= Fraction(1, 1) and dist >= 0
    c = sum(pts) / n
    scatter_c = sum((p - c) ** 2 for p in pts)
    scatter_x = sum((p - x_ref) ** 2 for p in pts)
    assert scatter_x == scatter_c + n * (c - x_ref) ** 2
    assert scatter_c <= scatter_x
    ed = dist * (1 + beta * s_deg)
    assert dist <= ed <= dist * (1 + beta)
    return {"centroid": str(c), "scatter_c": str(scatter_c), "ed": str(ed)}


def main() -> None:
    cases = [
        ([Fraction(1, 1), Fraction(3, 1), Fraction(5, 1)], Fraction(0, 1), Fraction(2, 1), Fraction(1, 2), Fraction(2, 3)),
        ([Fraction(1, 2), Fraction(3, 2)], Fraction(2, 1), Fraction(4, 1), Fraction(1, 4), Fraction(1, 2)),
        ([Fraction(-2, 1), Fraction(0, 1), Fraction(2, 1), Fraction(4, 1)], Fraction(1, 1), Fraction(3, 2), Fraction(1, 1), Fraction(0, 1)),
    ]
    out = [check_granular_ball(*c) for c in cases]
    assert out[0]["centroid"] == "3" and out[0]["scatter_c"] == "8" and out[0]["ed"] == "8/3"
    assert out[2]["ed"] == "3/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
