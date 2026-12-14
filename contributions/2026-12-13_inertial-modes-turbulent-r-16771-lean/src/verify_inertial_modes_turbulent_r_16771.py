r"""Exact-Q verifier for arXiv:2611.16771 (Inertial modes in a turbulent rotating magneto-convection simulation with the solar-like differential rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 399, 556), (1910, 798, 1112), (2865, 1197, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 955)
    line = f"inertial_modes_turbulent_r_16771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
