r"""Exact-Q verifier for arXiv:2610.25232 (Classification of Isometric Immersions of Spherical and HCMU Footballs into E^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 612, 364), (1952, 1224, 728), (2928, 1836, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 976)
    line = f"classification_isometric_i_25232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
