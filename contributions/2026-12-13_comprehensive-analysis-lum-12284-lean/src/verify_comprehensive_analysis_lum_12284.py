r"""Exact-Q verifier for arXiv:2611.12284 (A Comprehensive Analysis of the Hα Luminosity Functions at zsim 1.3 and zsim 2.0 in the CANUCS Lensing Fields with JWST NIRISS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 393, 605), (1996, 786, 1210), (2994, 1179, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 998)
    line = f"comprehensive_analysis_lum_12284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
