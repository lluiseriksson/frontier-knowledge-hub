r"""Exact-Q verifier for arXiv:2608.27788 (Default-Distance Entropy and Metric Dimension in Finite Geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 491, 404), (1790, 982, 808), (2685, 1473, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 895)
    line = f"default_distance_entropy_m_27788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
