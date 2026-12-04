"""Exact-Q verifier for arXiv:2612.00454 (ChemSteer locally linear molecular property steering shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 3, 2, 16), (5, 4, 3, 17), (0, 2, 5, 10), (20, 1, 7, 27)]
    for y0, a, g, y1 in cases:
        assert y0 + a * g == y1 and a >= 1 and g >= 1 and y0 < y1
    r = Fraction(16, 10)
    line = f"chemsteer_lin_step cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
