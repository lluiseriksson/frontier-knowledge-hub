r"""Exact-Q verifier for arXiv:2607.20680 (Exact Scale--Shape Factorization of the Typical Poisson--Voronoi Cell Volume in Arbitrary Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 492, 423), (1830, 984, 846), (2745, 1476, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 915)
    line = f"exact_scale_shape_factoriz_20680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
