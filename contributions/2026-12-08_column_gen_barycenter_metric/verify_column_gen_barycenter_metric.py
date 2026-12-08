"""Zero-float exact-Q verifier for arXiv:2612.11297 (Column Gen Barycenter)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def barycenter(weights: list[Fraction], pts: list[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
    w_sum = sum(weights)
    assert w_sum > 0 and all(w >= 0 for w in weights)
    ub = sum(w * x for w, (x, _) in zip(weights, pts)) / w_sum
    vb = sum(w * y for w, (_, y) in zip(weights, pts)) / w_sum
    return ub, vb


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)], [(Fraction(1), Fraction(2)), (Fraction(4), Fraction(0)), (Fraction(3), Fraction(6))], (Fraction(2), Fraction(3))),
        ([Fraction(2, 5), Fraction(3, 5)], [(Fraction(0), Fraction(5)), (Fraction(5), Fraction(0))], (Fraction(3), Fraction(2))),
        ([Fraction(1), Fraction(1)], [(Fraction(2), Fraction(4)), (Fraction(6), Fraction(8))], (Fraction(4), Fraction(6))),
    ]
    digests = []
    for ws, pts, ref in cases:
        ub, vb = barycenter(ws, pts)
        # Parallel axis identity: sum w_i ||p_i - ref||^2 == sum w_i ||p_i - bar||^2 + (sum w_i) ||bar - ref||^2
        inert_bar = sum(w * ((x - ub) ** 2 + (y - vb) ** 2) for w, (x, y) in zip(ws, pts))
        inert_ref = sum(w * ((x - ref[0]) ** 2 + (y - ref[1]) ** 2) for w, (x, y) in zip(ws, pts))
        d2 = (ub - ref[0]) ** 2 + (vb - ref[1]) ** 2
        assert inert_ref == inert_bar + sum(ws) * d2
        assert inert_bar <= inert_ref
        digests.append({"ub": f"{ub.numerator}/{ub.denominator}", "d2": f"{d2.numerator}/{d2.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
