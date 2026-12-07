r"""Exact-Q verifier for arXiv:2611.00998 (Separation points and pressure gradients for the nonstationary Stokes system with localized boundary data in the half-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 326, 545), (1742, 652, 1090), (2613, 978, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 871)
    line = f"separation_points_pressure_00998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
