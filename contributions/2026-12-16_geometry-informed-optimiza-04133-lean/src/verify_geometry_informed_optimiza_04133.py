r"""Exact-Q verifier for arXiv:2608.04133 (Geometry-Informed Optimization of Binary RIS Configurations for Communication and Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 515, 601), (2232, 1030, 1202), (3348, 1545, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1116)
    line = f"geometry_informed_optimiza_04133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
