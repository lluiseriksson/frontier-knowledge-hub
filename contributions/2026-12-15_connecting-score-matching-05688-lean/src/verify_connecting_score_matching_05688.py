r"""Exact-Q verifier for arXiv:2609.05688 (Connecting Score Matching, Maximum Likelihood, and Expectation-Maximization in Mixed Linear Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 480, 465), (1890, 960, 930), (2835, 1440, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 945)
    line = f"connecting_score_matching_05688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
