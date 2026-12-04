#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00507 (Certified soft aggregation over semantic facets)."""
import hashlib
from fractions import Fraction

def main() -> None:
    lo, hi = Fraction(1, 1), Fraction(5, 1)  # 1-to-5 star ratings
    s_k, w_k = Fraction(34, 1), Fraction(8, 1)
    lines = []
    for w_rem in [Fraction(2, 1), Fraction(1, 1), Fraction(1, 4), Fraction(0, 1)]:
        lb = (s_k + lo * w_rem) / (w_k + w_rem)
        ub = (s_k + hi * w_rem) / (w_k + w_rem)
        width = ub - lb
        assert width == (hi - lo) * w_rem / (w_k + w_rem)
        # True aggregate for midpoint tail rating 3.5 lies inside [lb, ub]
        true_agg = (s_k + Fraction(7, 2) * w_rem) / (w_k + w_rem)
        assert lb <= true_agg <= ub
        lines.append(f"w_rem={w_rem}: [{lb}, {ub}] width={width}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
