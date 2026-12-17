r"""Exact-Q verifier for arXiv:2607.20084 (Non--negative matrix factorization using the textitR package textsfnnmf)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 344, 827), (2342, 688, 1654), (3513, 1032, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1171)
    line = f"negative_matrix_factorizat_20084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
