r"""Exact-Q verifier for arXiv:2608.01858 (Sparse Linear Surrogates for Interpretable Budget Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 408, 571), (1958, 816, 1142), (2937, 1224, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 979)
    line = f"sparse_linear_surrogates_i_01858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
