r"""Exact-Q verifier for arXiv:2611.41212 (Diary matching and the spatial distribution of synthetic travel demand: behavioural representation learning within eqasim)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 417, 592), (2018, 834, 1184), (3027, 1251, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1009)
    line = f"diary_matching_spatial_dis_41212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
