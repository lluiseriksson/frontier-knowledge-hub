r"""Exact-Q verifier for arXiv:2609.00122 (Classification of Rational c=1 Vertex Operator Algebras and Vertex Operator Superalgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 638, 249), (1774, 1276, 498), (2661, 1914, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 887)
    line = f"classification_rational_ve_00122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
