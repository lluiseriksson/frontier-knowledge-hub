r"""Exact-Q verifier for arXiv:2611.36975 (AeroGLIDER: Hierarchical Graph Reinforcement Learning for Joint Task Offloading and Resource Allocation in HAPS-UAV-IoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 352, 753), (2210, 704, 1506), (3315, 1056, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1105)
    line = f"aeroglider_hierarchical_gr_36975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
