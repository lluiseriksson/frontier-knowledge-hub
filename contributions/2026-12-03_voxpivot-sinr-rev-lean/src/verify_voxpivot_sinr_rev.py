"""Exact-Q verifier for arXiv:2612.04187 (VoxPivot interference-aware camera view-reversal SINR)."""
import hashlib
from fractions import Fraction

def main():
    s1, s2 = Fraction(10, 1), Fraction(8, 1)
    # Interferer config A: I1=2, I2=5 -> View 1 wins (5 > 8/5)
    # Interferer config B (swapped): I1=5, I2=2 -> View 2 wins (4 > 2)!
    assert s1 / 2 > s2 / 5
    assert s2 / 2 > s1 / 5
    line = f"cfgA:({s1/2},{s2/5}) cfgB:({s1/5},{s2/2}) view_reversal=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
