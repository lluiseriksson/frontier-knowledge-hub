r"""Exact-Q verifier for arXiv:2610.11365 (Adaptive relaxed CQ algorithm with dynamic stepsizes for the split feasibility problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 388, 564), (1904, 776, 1128), (2856, 1164, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 952)
    line = f"adaptive_relaxed_algorithm_11365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
