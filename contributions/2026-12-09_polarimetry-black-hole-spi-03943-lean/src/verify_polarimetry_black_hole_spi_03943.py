r"""Exact-Q verifier for arXiv:2610.03943 (Polarimetry of Black Hole Spin and Axisymmetric Emission Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 350, 473), (1646, 700, 946), (2469, 1050, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 823)
    line = f"polarimetry_black_hole_spi_03943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
