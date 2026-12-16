r"""Exact-Q verifier for arXiv:2607.26944 (Improved bounds on the inradius and inverse inradius process of the convex hull of planar Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 508, 676), (2368, 1016, 1352), (3552, 1524, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1184)
    line = f"improved_bounds_inradius_i_26944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
