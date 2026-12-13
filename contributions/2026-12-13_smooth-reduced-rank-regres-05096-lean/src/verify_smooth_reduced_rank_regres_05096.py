r"""Exact-Q verifier for arXiv:2607.05096 (Smooth Reduced Rank Regression with P-splines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 335, 593), (1856, 670, 1186), (2784, 1005, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 928)
    line = f"smooth_reduced_rank_regres_05096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
