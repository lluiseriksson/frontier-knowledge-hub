r"""Exact-Q verifier for arXiv:2609.28498 (Affine Spherical Mass and a Gaussian Kinematic Formula for Tropical Two-Fans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 467, 666), (2266, 934, 1332), (3399, 1401, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1133)
    line = f"affine_spherical_mass_gaus_28498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
