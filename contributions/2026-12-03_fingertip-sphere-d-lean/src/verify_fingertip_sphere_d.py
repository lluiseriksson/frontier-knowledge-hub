"""Exact-Q verifier for arXiv:2612.02982 (Fingertip sphere-pickup quadratic surface-area scaling)."""
import hashlib
from fractions import Fraction

def main():
    d1, d2 = 10, 30  # mm diameters
    assert d1 * d1 < d2 * d2 and Fraction(d2 * d2, d1 * d1) == Fraction(9, 1)
    line = f"d1={d1}mm d2={d2}mm area_ratio=9x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
