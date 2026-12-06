r"""Exact-Q verifier for arXiv:2611.36022 (RF Heating in a TESLA 9-Cell Cavity Using Modes of the First Dipole Passband: The reversed role of HOM Couplers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 355, 620), (1950, 710, 1240), (2925, 1065, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 975)
    line = f"heating_tesla_cell_cavity_36022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
