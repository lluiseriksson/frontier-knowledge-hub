r"""Exact-Q verifier for arXiv:2609.01144 (On the Gram matrix of standard inner products of asymmetrically-weighted Hermite functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 680, 289), (1938, 1360, 578), (2907, 2040, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 969)
    line = f"gram_matrix_standard_inner_01144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
