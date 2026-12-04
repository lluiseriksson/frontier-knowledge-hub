"""Exact-Q verifier for arXiv:2612.05511 (ContiStyle3D continuous texture-color convex interpolation endpoint bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 100, 40, 80), (50, 100, 20, 60), (75, 100, 10, 90)]
    for alpha, den, c_base, c_style in cases:
        val = (den - alpha) * c_base + alpha * c_style
        assert den * c_base <= val <= den * c_style
    r = Fraction(75 * 40 + 25 * 80, 100)
    line = f"contistyle3d cases={len(cases)} blend0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
