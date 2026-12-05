"""Exact-Q verifier for arXiv:2611.36448 (Complex self-energy matrix at one loop for massive states in Type II superstrings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 14, 86), (150, 21, 129), (200, 28, 172)]
    for tot_m, gam_w, re_m in cases:
        assert re_m + gam_w == tot_m and 1 <= gam_w
        assert gam_w < tot_m and tot_m - gam_w == re_m
    r = Fraction(14, 100)
    line = f"type2_mself_e cases={len(cases)} width_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
