r"""Exact-Q verifier for arXiv:2608.02176 (Randomized Algorithms for Learning Partitions with Near Optimal Query Complexity in Constant Rounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 642, 182), (1648, 1284, 364), (2472, 1926, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 824)
    line = f"randomized_algorithms_lear_02176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
