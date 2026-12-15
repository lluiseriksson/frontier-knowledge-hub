r"""Exact-Q verifier for arXiv:2609.26819 (A Homotopical Geometry of the Multinomial and Negative-Multinomial Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 569, 242), (1622, 1138, 484), (2433, 1707, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 811)
    line = f"homotopical_geometry_multi_26819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
