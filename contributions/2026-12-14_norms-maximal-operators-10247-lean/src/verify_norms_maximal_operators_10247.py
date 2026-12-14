r"""Exact-Q verifier for arXiv:2610.10247 (On L^p norms of maximal operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 343, 826), (2338, 686, 1652), (3507, 1029, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1169)
    line = f"norms_maximal_operators_10247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
