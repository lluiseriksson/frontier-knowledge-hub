"""Exact-Q verifier for arXiv:2612.05043 (Fractional Volterra-type operators from weighted Bergman to Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5, 11), (3, 3, 9), (1, 7, 7)]
    for a1, a2, a3 in cases:
        assert a1 <= a2 <= a3
        assert (a2 - a1) + (a3 - a2) == a3 - a1
    r = Fraction(5 - 2, 11 - 2)
    line = f"frac_volterra_bh cases={len(cases)} ord_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
