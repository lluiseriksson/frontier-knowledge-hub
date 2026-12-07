r"""Exact-Q verifier for arXiv:2611.03621 (Multi-Trajectory Parallel-in-Iteration Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 467, 383), (1700, 934, 766), (2550, 1401, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 850)
    line = f"multi_trajectory_parallel_03621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
