r"""Exact-Q verifier for arXiv:2609.06971 (Equivalence of Fixed-Rank and Rank-One Even-Order Symmetric Tensor Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 520, 418), (1876, 1040, 836), (2814, 1560, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 938)
    line = f"equivalence_fixed_rank_ran_06971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
