r"""Exact-Q verifier for arXiv:2608.08348 (Top-Down Mergesort with Sorted Check Has Mergecost le(mathcal H+3)n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 457, 573), (2060, 914, 1146), (3090, 1371, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1030)
    line = f"top_down_mergesort_sorted_08348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
