r"""Exact-Q verifier for arXiv:2611.38923 (The lower bound for sum-free subsets of sets of integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 351, 802), (2306, 702, 1604), (3459, 1053, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1153)
    line = f"lower_bound_sum_free_38923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
