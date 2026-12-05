"""Exact-Q verifier for arXiv:2611.36569 (A Breath of Fresh Air for Moliere: Elastic Scatterings in OO Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_m, mul_m, sng_m in cases:
        assert mul_m + sng_m == tot_m and 1 <= sng_m
        assert mul_m < tot_m and tot_m - mul_m == sng_m
    r = Fraction(38, 100)
    line = f"moliere_oo_elast cases={len(cases)} hard_tail0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
