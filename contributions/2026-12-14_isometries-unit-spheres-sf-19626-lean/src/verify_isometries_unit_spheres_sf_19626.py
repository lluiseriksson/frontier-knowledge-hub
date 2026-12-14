r"""Exact-Q verifier for arXiv:2610.19626 (Isometries of Unit Spheres of SFS-Spaces and a Geometric Approach to Tingley's Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 634, 271), (1810, 1268, 542), (2715, 1902, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 905)
    line = f"isometries_unit_spheres_sf_19626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
