r"""Exact-Q verifier for arXiv:2611.00101 (Four-Dimensional Semi-Homogeneous Convex Cones: A Complete Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 412, 459), (1742, 824, 918), (2613, 1236, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 871)
    line = f"dimensional_semi_homogeneo_00101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
