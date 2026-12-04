#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00330 (Crude vs life-table death rate gap)."""
import hashlib
from fractions import Fraction

def main() -> None:
    e0 = Fraction(80, 1)
    ldr = Fraction(1, 1) / e0  # 12.5 per 1000
    # Stationary population: B = 1000/yr, P = 80000, D = 1000 -> CDR == LDR
    assert Fraction(1000, 80000) == ldr
    # Younger growing population: P = 100000, D = 800 -> CDR = 8/1000 < 12.5/1000
    cdr_young = Fraction(800, 100000)
    gap = ldr - cdr_young
    assert gap == Fraction(100000 - 800 * 80, 100000 * 80)
    assert gap == Fraction(9, 2000)
    lines = [f"e0={e0} LDR={ldr} CDR_young={cdr_young} gap={gap}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
