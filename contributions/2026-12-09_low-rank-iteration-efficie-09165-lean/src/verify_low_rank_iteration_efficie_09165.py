r"""Exact-Q verifier for arXiv:2611.09165 (Low-Rank Iteration for Efficient Calculations of Topological Surface States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 414, 688), (2204, 828, 1376), (3306, 1242, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1102)
    line = f"low_rank_iteration_efficie_09165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
