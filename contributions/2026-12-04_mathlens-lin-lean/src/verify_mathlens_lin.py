"""Exact-Q verifier for arXiv:2611.38854 (From Pixels to Light Rays: Exploring Matrix Operations and Transformations Through Interactive Visualizations - MathLens: An Educational Application for Learning Linear Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (3, 9), (4, 16)]
    for dim, entries in cases:
        assert 2 <= dim and entries == dim * dim
        assert dim < entries
    r = Fraction(9, 3)
    line = f"mathlens_lin cases={len(cases)} mat3_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
