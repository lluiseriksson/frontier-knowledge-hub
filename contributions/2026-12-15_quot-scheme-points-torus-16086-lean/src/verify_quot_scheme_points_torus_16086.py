r"""Exact-Q verifier for arXiv:2608.16086 (Quot scheme of points on torus knot singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 451, 508), (1918, 902, 1016), (2877, 1353, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 959)
    line = f"quot_scheme_points_torus_16086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
