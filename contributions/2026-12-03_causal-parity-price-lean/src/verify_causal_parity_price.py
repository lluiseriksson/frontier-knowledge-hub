#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00911 (Causal graph price of demographic parity)."""
import hashlib
from fractions import Fraction

def main() -> None:
    p0, p1 = Fraction(3, 10), Fraction(7, 10)
    dp_gap = abs(p1 - p0)
    assert dp_gap == Fraction(2, 5)
    # Any common post-intervention rate c in [0, 1] requires total flip mass >= dp_gap / 2 (avg)
    for num in range(0, 11):
        c = Fraction(num, 10)
        tot_shift = abs(p0 - c) + abs(p1 - c)
        assert tot_shift >= dp_gap
        if p0 <= c <= p1:
            assert tot_shift == dp_gap
    lines = [f"p0={p0} p1={p1} min_total_shift={dp_gap} min_avg_flip={dp_gap / 2}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
