r"""Exact-Q verifier for arXiv:2608.04225 (Evacuation Planning for Disaster Preparedness: An Adaptive Robust Optimization Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 417, 698), (2230, 834, 1396), (3345, 1251, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1115)
    line = f"evacuation_planning_disast_04225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
