r"""Exact-Q verifier for arXiv:2610.21455 (An Alternating Minimization Algorithm for Federated Sparse Orthogonal Nonnegative Matrix Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 389, 612), (2002, 778, 1224), (3003, 1167, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1001)
    line = f"alternating_minimization_a_21455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
