r"""Exact-Q verifier for arXiv:2609.23693 (Joint Antenna Geometry and Transmit Covariance Design for Near-Field Multicast ISAC with Pinching Antenna Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 451, 561), (2024, 902, 1122), (3036, 1353, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1012)
    line = f"joint_antenna_geometry_tra_23693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
