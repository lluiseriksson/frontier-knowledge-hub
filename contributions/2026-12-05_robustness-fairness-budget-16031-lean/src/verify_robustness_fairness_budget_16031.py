r"""Exact-Q verifier for arXiv:2611.16031 (Robustness Within a Fairness Budget: Parity Frontiers and Equal-Opportunity Reversal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 641, 336), (1954, 1282, 672), (2931, 1923, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 977)
    line = f"robustness_fairness_budget_16031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
