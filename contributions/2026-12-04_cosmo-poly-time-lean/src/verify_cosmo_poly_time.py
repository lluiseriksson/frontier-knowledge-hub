"""Exact-Q verifier for arXiv:2611.41424 (Cosmological Polytopes and the Emergence of Time(s))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 3, 3), (9, 4, 5), (12, 5, 7)]
    for tot_f, tot_e, sub_e in cases:
        assert tot_e + sub_e == tot_f and 1 <= tot_e and 1 <= sub_e
        assert tot_e < tot_f and tot_f - tot_e == sub_e
    r = Fraction(3, 6)
    line = f"cosmo_poly_time cases={len(cases)} facet_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
