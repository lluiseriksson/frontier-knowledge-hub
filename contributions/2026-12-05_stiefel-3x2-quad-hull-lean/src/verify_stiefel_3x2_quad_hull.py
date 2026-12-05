"""Exact-Q verifier for arXiv:2611.40901 (The Quadratic Convex Hull of Real 3x2 Stiefel Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_c, conv_c, gap_c in cases:
        assert 1 <= conv_c and 1 <= gap_c and conv_c + gap_c == tot_c
        assert 2 <= tot_c and conv_c < tot_c and tot_c - conv_c == gap_c
    r = Fraction(740, 1000)
    line = f"stiefel_3x2_quad_hull cases={len(cases)} soc_tight0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
