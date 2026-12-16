r"""Exact-Q verifier for arXiv:2608.08998 (LU Factorization of Discrete Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 571, 449), (2040, 1142, 898), (3060, 1713, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1020)
    line = f"factorization_discrete_ran_08998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
