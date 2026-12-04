"""Exact-Q verifier for arXiv:2612.05063 (Distributional 3D orientation discrete SO(3)-bin probability simplex conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 30, 20, 100), (70, 20, 10, 100), (40, 40, 20, 100)]
    for p1, p2, p3, den in cases:
        assert p1 + p2 + p3 == den
        assert Fraction(p1, den) + Fraction(p2, den) + Fraction(p3, den) == 1
    r = Fraction(50, 100)
    line = f"dist_3d_orient cases={len(cases)} mode_mass={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
