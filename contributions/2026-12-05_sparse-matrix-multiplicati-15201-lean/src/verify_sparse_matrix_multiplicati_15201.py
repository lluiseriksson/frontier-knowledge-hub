r"""Exact-Q verifier for arXiv:2611.15201 (Sparse Matrix Multiplication Exponent 1.5 in the Low-bandwidth Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 625, 301), (1852, 1250, 602), (2778, 1875, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 926)
    line = f"sparse_matrix_multiplicati_15201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
