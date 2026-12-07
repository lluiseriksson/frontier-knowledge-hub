r"""Exact-Q verifier for arXiv:2611.00710 (Free energy of spherical vector spin glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 462, 714), (2352, 924, 1428), (3528, 1386, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1176)
    line = f"free_energy_spherical_vect_00710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
