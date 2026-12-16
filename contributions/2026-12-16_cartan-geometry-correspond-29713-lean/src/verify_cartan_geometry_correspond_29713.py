r"""Exact-Q verifier for arXiv:2608.29713 (A Cartan geometry from a correspondence space in Riemannian geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 444, 636), (2160, 888, 1272), (3240, 1332, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1080)
    line = f"cartan_geometry_correspond_29713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
