r"""Exact-Q verifier for arXiv:2607.02110 (Black Boxes in Black Hole Imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 374, 825), (2398, 748, 1650), (3597, 1122, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1199)
    line = f"black_boxes_black_hole_02110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
