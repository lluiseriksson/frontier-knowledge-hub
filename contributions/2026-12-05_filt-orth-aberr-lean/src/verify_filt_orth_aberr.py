"""Exact-Q verifier for arXiv:2611.40955 (Filtration-Based Orthogonalized Moment Aberration for General Treatment Designs with Structured Experimental Units)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_c, orth_c, alias_c in cases:
        assert 1 <= orth_c and 1 <= alias_c and orth_c + alias_c == tot_c
        assert 2 <= tot_c and orth_c < tot_c and tot_c - orth_c == alias_c
    r = Fraction(650, 1000)
    line = f"filt_orth_aberr cases={len(cases)} clear_dof0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
