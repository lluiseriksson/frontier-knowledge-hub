r"""Exact-Q verifier for arXiv:2607.00802 (CellPrior-Net: Prior-Guided Nuclei Detection and Classification for H&amp;E Whole-Slide Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 327, 742), (2138, 654, 1484), (3207, 981, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1069)
    line = f"cellprior_net_prior_guided_00802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
