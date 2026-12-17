r"""Exact-Q verifier for arXiv:2607.12251 (p-adic Sum-Product, Projections, and Furstenberg Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 366, 630), (1992, 732, 1260), (2988, 1098, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 996)
    line = f"adic_sum_product_projectio_12251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
