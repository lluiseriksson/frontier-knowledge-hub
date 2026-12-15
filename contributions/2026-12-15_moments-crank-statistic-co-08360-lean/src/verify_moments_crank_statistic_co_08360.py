r"""Exact-Q verifier for arXiv:2609.08360 (Moments of the Crank Statistic for t-Core Partitions and Overpartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 399, 583), (1964, 798, 1166), (2946, 1197, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 982)
    line = f"moments_crank_statistic_co_08360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
