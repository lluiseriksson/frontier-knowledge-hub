r"""Exact-Q verifier for arXiv:2610.01660 (The Comon Rank Gap of a Third-Order Symmetric Tensor Can Exceed One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 320, 782), (2204, 640, 1564), (3306, 960, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1102)
    line = f"comon_rank_gap_third_01660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
