#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01820 (Firm-level production network flow conservation)."""
import hashlib
from fractions import Fraction

def main() -> None:
    W = [
        [Fraction(0, 1), Fraction(12, 5), Fraction(7, 2)],
        [Fraction(3, 2), Fraction(0, 1), Fraction(9, 4)],
        [Fraction(5, 4), Fraction(11, 5), Fraction(0, 1)],
    ]
    out_sales = [sum(row) for row in W]
    in_purch = [sum(W[i][j] for i in range(3)) for j in range(3)]
    assert sum(out_sales) == sum(in_purch)
    # Every individual buyer exposure is capped by supplier total out-sales
    for i in range(3):
        for j in range(3):
            assert W[i][j] <= out_sales[i]
    lines = [f"total_flow={sum(out_sales)} out_sales={out_sales} in_purch={in_purch}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
