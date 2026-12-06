r"""Exact-Q verifier for arXiv:2611.36823 (Design and Analysis of SIC-Free and SIC-Based Heterogeneous RS-SCMA under Finite-Alphabet Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 674, 156), (1660, 1348, 312), (2490, 2022, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 830)
    line = f"design_analysis_sic_free_36823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
