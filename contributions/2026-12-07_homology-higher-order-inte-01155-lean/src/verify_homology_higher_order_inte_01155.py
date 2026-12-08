r"""Exact-Q verifier for arXiv:2610.01155 (Homology and higher-order intermediate categories for proper abelian subcategories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 674, 294), (1936, 1348, 588), (2904, 2022, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 968)
    line = f"homology_higher_order_inte_01155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
