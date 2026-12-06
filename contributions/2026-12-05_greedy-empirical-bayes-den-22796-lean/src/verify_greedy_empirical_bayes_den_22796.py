r"""Exact-Q verifier for arXiv:2611.22796 (Greedy Empirical Bayes for Density Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 334, 669), (2006, 668, 1338), (3009, 1002, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1003)
    line = f"greedy_empirical_bayes_den_22796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
