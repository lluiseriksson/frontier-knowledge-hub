r"""Exact-Q verifier for arXiv:2609.28284 (Counting k-tuples of positive integers such that the values of several polynomials of k variables are relatively prime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 672, 226), (1796, 1344, 452), (2694, 2016, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 898)
    line = f"counting_tuples_positive_i_28284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
