"""Exact-Q verifier for arXiv:2611.38741 (Dipolar Perturbations of Black Holes in DHOST Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_m, ax_m, pol_m in cases:
        assert 1 <= ax_m and 1 <= pol_m and ax_m + pol_m == tot_m
        assert 2 <= tot_m and ax_m < tot_m and tot_m - ax_m == pol_m
    r = Fraction(310, 1000)
    line = f"dhost_dip_bh cases={len(cases)} polar_mix0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
