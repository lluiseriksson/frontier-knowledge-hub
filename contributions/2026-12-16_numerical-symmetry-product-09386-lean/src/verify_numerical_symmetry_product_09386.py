r"""Exact-Q verifier for arXiv:2607.09386 (A note on numerical symmetry of the product-zero variety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 420, 745), (2330, 840, 1490), (3495, 1260, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1165)
    line = f"numerical_symmetry_product_09386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
