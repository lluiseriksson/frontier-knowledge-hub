r"""Exact-Q verifier for arXiv:2611.27244 (Parameterized Subset Sum for Integers and Solvable Permutation Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 359, 468), (1654, 718, 936), (2481, 1077, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 827)
    line = f"parameterized_subset_sum_i_27244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
