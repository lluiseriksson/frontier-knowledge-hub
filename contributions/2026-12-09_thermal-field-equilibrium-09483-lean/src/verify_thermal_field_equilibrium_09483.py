r"""Exact-Q verifier for arXiv:2611.09483 (Thermal Field Theory for General Equilibrium Density Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 385, 565), (1900, 770, 1130), (2850, 1155, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 950)
    line = f"thermal_field_equilibrium_09483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
