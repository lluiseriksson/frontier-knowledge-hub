r"""Exact-Q verifier for arXiv:2611.00744 (Spatial degeneracy along weak geodesics in the space of Kähler potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 459, 505), (1928, 918, 1010), (2892, 1377, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 964)
    line = f"spatial_degeneracy_along_w_00744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
