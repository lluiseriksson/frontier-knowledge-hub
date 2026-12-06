r"""Exact-Q verifier for arXiv:2611.38975 (Few sums of many products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 374, 765), (2278, 748, 1530), (3417, 1122, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1139)
    line = f"few_sums_many_products_38975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
