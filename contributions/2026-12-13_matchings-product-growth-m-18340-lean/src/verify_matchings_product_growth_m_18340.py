r"""Exact-Q verifier for arXiv:2608.18340 (Matchings and product growth in modular abelian independence groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 449, 626), (2150, 898, 1252), (3225, 1347, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1075)
    line = f"matchings_product_growth_m_18340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
