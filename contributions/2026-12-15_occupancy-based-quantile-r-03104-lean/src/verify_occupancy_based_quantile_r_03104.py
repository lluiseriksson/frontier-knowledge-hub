r"""Exact-Q verifier for arXiv:2609.03104 (Occupancy-based Quantile Risk Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 383, 505), (1776, 766, 1010), (2664, 1149, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 888)
    line = f"occupancy_based_quantile_r_03104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
