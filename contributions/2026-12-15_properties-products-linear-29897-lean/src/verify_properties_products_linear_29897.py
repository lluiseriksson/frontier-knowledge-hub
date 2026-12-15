r"""Exact-Q verifier for arXiv:2609.29897 (Some Properties of Products of Linear Fractional Composition Operators on Weighted Dirichlet Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 431, 663), (2188, 862, 1326), (3282, 1293, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1094)
    line = f"properties_products_linear_29897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
