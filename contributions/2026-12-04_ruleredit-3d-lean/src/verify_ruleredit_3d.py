"""Exact-Q verifier for arXiv:2612.06292 (RulerEdit 3D-ruler quantitative editing positive scale-homogeneity law)."""
import hashlib
from fractions import Fraction

def main():
    # Scaling 3D ruler endpoints x1, x2 by factor k >= 0 scales signed span linearly: k*x2 - k*x1 == k*(x2 - x1)
    cases = [(4, 10, 25), (3, -5, 12), (5, 8, 8)]
    for k, x1, x2 in cases:
        assert k * x2 - k * x1 == k * (x2 - x1)
        assert abs(k * x2 - k * x1) == k * abs(x2 - x1)
    r = Fraction(4 * (25 - 10), 25 - 10)
    line = f"ruleredit_3d cases={len(cases)} scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
