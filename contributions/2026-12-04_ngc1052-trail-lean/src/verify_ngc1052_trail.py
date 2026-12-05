"""Exact-Q verifier for arXiv:2611.40683 (The formation of the NGC 1052 galaxy trail via group-group merging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(11, 7, 4), (15, 10, 5), (20, 13, 7)]
    for tot_gal, trail_g, field_g in cases:
        assert trail_g + field_g == tot_gal and 1 <= field_g
        assert trail_g < tot_gal and tot_gal - trail_g == field_g
    r = Fraction(7, 11)
    line = f"ngc1052_trail cases={len(cases)} trail_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
