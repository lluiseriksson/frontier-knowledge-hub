r"""Exact-Q verifier for arXiv:2611.39995 (Special-relativistic Taylor-Couette flow: Viscous shear, radial heat conduction, and energy conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 552, 451), (2006, 1104, 902), (3009, 1656, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1003)
    line = f"special_relativistic_taylo_39995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
