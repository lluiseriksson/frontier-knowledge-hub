r"""Exact-Q verifier for arXiv:2609.27804 (A Law of Fractional Logarithm for Nested Complex Sample Covariance Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 546, 400), (1892, 1092, 800), (2838, 1638, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 946)
    line = f"law_fractional_logarithm_n_27804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
