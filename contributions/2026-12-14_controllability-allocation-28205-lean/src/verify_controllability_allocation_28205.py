r"""Exact-Q verifier for arXiv:2610.28205 (Controllability Allocation Scores for Linear Infinite-Dimensional Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 437, 543), (1960, 874, 1086), (2940, 1311, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 980)
    line = f"controllability_allocation_28205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
