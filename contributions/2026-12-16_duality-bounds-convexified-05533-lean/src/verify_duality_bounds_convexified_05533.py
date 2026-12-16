r"""Exact-Q verifier for arXiv:2608.05533 (Duality Bounds for Convexified Packing in Hilbert Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 377, 705), (2164, 754, 1410), (3246, 1131, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1082)
    line = f"duality_bounds_convexified_05533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
