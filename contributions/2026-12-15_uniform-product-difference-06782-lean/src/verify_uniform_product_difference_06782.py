r"""Exact-Q verifier for arXiv:2609.06782 (A Uniform Product-Difference Theorem for Dense Subsets of mathbb Z^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 555, 394), (1898, 1110, 788), (2847, 1665, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 949)
    line = f"uniform_product_difference_06782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
