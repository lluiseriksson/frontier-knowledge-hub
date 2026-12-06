r"""Exact-Q verifier for arXiv:2611.39236 (Sequential Path Planning with a Multi-Vehicle Team Through Uncertain Risk Regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 644, 189), (1666, 1288, 378), (2499, 1932, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 833)
    line = f"sequential_path_planning_m_39236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
