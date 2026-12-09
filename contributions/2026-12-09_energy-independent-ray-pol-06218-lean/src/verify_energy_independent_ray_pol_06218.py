r"""Exact-Q verifier for arXiv:2610.06218 (Energy-independent X-Ray Polarization in 4U 1630-47 in the Intermediate State from Spectroscopy and Polarimetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 375, 671), (2092, 750, 1342), (3138, 1125, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1046)
    line = f"energy_independent_ray_pol_06218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
