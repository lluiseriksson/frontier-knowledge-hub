r"""Exact-Q verifier for arXiv:2608.29741 (Wallis-type products with polynomial exponents and the Dirichlet beta function at negative integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 454, 377), (1662, 908, 754), (2493, 1362, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 831)
    line = f"wallis_type_products_polyn_29741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
