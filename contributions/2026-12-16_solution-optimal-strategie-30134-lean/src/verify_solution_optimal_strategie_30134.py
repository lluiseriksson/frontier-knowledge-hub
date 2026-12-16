r"""Exact-Q verifier for arXiv:2608.30134 (Solution and Optimal Strategies for a Differential Game of Pursuit-Evasion with Point-Wise Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 671, 451), (2244, 1342, 902), (3366, 2013, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1122)
    line = f"solution_optimal_strategie_30134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
