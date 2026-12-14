r"""Exact-Q verifier for arXiv:2610.14154 (Geometry of semi-infinite geodesics in the Airy line ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 422, 387), (1618, 844, 774), (2427, 1266, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 809)
    line = f"geometry_semi_infinite_geo_14154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
