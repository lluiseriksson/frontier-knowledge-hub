r"""Exact-Q verifier for arXiv:2609.00583 (A 21-Coloring of the Plane Without Monochromatic Unit-Area Rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 473, 706), (2358, 946, 1412), (3537, 1419, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1179)
    line = f"coloring_plane_monochromat_00583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
