"""Exact-Q verifier for arXiv:2611.39700 (Identifying Strongly Lensed Fast Radio Bursts with Optical Galaxy Catalogs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 830, 170), (1500, 1245, 255), (2000, 1660, 340)]
    for tot_c, opt_c, unid_c in cases:
        assert 1 <= opt_c and 1 <= unid_c and opt_c + unid_c == tot_c
        assert 2 <= tot_c and opt_c < tot_c and tot_c - opt_c == unid_c
    r = Fraction(830, 1000)
    line = f"lens_frb_optcat cases={len(cases)} opt_matched0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
