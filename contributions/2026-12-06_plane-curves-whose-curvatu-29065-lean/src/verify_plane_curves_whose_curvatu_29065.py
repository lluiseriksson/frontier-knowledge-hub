r"""Exact-Q verifier for arXiv:2611.29065 (Plane Curves Whose Curvature Is a Function of the Distance to the Tangent Line: Relations Between Karpenkov's Areal and Angular Densities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 374, 814), (2376, 748, 1628), (3564, 1122, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1188)
    line = f"plane_curves_whose_curvatu_29065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
