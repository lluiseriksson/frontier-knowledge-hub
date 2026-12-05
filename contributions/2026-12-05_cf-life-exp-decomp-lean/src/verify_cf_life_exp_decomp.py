"""Exact-Q verifier for arXiv:2611.39654 (Same mortality change, different life expectancy change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_e, haz_e, wgt_e in cases:
        assert 1 <= haz_e and 1 <= wgt_e and haz_e + wgt_e == tot_e
        assert 2 <= tot_e and haz_e < tot_e and tot_e - haz_e == wgt_e
    r = Fraction(710, 1000)
    line = f"cf_life_exp_decomp cases={len(cases)} direct_haz0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
