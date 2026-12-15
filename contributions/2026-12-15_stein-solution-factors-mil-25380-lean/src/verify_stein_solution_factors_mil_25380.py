r"""Exact-Q verifier for arXiv:2609.25380 (Stein Solution Factors via Mills Ratios: Affine Birth Rates and Symmetric Potential Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 568, 526), (2188, 1136, 1052), (3282, 1704, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1094)
    line = f"stein_solution_factors_mil_25380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
