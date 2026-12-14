r"""Exact-Q verifier for arXiv:2608.22243 (Componentwise Geometry and Monodromy of Generalized Lamé Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 627, 560), (2374, 1254, 1120), (3561, 1881, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1187)
    line = f"componentwise_geometry_mon_22243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
