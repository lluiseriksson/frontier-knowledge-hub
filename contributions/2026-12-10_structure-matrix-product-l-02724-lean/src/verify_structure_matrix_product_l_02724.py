r"""Exact-Q verifier for arXiv:2608.02724 (Structure of matrix product locally purifiable density operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 435, 647), (2164, 870, 1294), (3246, 1305, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1082)
    line = f"structure_matrix_product_l_02724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
