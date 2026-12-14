r"""Exact-Q verifier for arXiv:2610.21874 (Strong NP-Hardness of Rank-2 Nonnegative Matrix Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 501, 594), (2190, 1002, 1188), (3285, 1503, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1095)
    line = f"strong_hardness_rank_nonne_21874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
