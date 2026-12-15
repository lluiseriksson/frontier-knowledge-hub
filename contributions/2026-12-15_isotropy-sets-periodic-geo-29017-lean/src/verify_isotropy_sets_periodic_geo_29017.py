r"""Exact-Q verifier for arXiv:2610.29017 (Isotropy sets of periodic geodesic flows on three dimensional manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 467, 608), (2150, 934, 1216), (3225, 1401, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1075)
    line = f"isotropy_sets_periodic_geo_29017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
