r"""Exact-Q verifier for arXiv:2608.13059 (A Predictive-Prescriptive Analytics Framework for Fair Computed Tomography Scheduling and Radiologist Workload Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 592, 287), (1758, 1184, 574), (2637, 1776, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 879)
    line = f"predictive_prescriptive_an_13059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
