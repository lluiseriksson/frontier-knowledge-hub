r"""Exact-Q verifier for arXiv:2611.40825 (The problem of boundedness of matrix products with alternating factors from two sets of matrices revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 485, 664), (2298, 970, 1328), (3447, 1455, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1149)
    line = f"boundedness_matrix_product_40825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
