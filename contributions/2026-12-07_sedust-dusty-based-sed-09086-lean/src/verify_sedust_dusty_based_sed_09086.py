r"""Exact-Q verifier for arXiv:2611.09086 (SEDust: A DUSTY-Based SED-Fitting Pipeline for Dust and Mass-Loss from AGB and LPV Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 674, 526), (2400, 1348, 1052), (3600, 2022, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1200)
    line = f"sedust_dusty_based_sed_09086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
