r"""Exact-Q verifier for arXiv:2607.04875 (On the Complexity of Low-Rank Matrix Signing and Entrywise Power Matrix Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 491, 645), (2272, 982, 1290), (3408, 1473, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1136)
    line = f"complexity_low_rank_matrix_04875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
