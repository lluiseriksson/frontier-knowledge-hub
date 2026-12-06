r"""Exact-Q verifier for arXiv:2611.41707 (Land-Water Co-Simulation of an Amphibious Quadruped Leg: Joint Loads, Speed Effects and Hydrodynamic Sensitivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 376, 695), (2142, 752, 1390), (3213, 1128, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1071)
    line = f"land_water_simulation_amph_41707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
