#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02723 (JEDI observation-space Kalman assimilation)."""
import hashlib
from fractions import Fraction

def kalman_var(b: Fraction, o: Fraction) -> Fraction:
    return (b * o) / (b + o)

def main() -> None:
    o = Fraction(9, 10)
    prev = Fraction(0, 1)
    for num in range(1, 15):
        b = Fraction(num, 5)
        va = kalman_var(b, o)
        assert va <= b and va <= o
        assert va > prev
        # Precision additivity: 1/va = 1/b + 1/o
        assert Fraction(1, 1) / va == Fraction(1, 1) / b + Fraction(1, 1) / o
        prev = va
    lines = [f"o={o} va(b=1)={kalman_var(Fraction(1,1), o)} va(b=2)={kalman_var(Fraction(2,1), o)}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
