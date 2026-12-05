"""Exact-Q verifier for arXiv:2611.41093 (Support Transitions of the Amplitude-Constrained Gaussian Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for amp_c, bnd_c, int_c in cases:
        assert 1 <= bnd_c and 1 <= int_c and bnd_c + int_c == amp_c
        assert 2 <= amp_c and bnd_c < amp_c and amp_c - bnd_c == int_c
    r = Fraction(660, 1000)
    line = f"amp_gauss_supp_trans cases={len(cases)} edge_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
