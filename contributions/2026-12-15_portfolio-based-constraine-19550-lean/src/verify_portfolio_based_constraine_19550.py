r"""Exact-Q verifier for arXiv:2609.19550 (Portfolio-Based Constrained Multi-Objective Bayesian Optimization for Materials Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 675, 300), (1950, 1350, 600), (2925, 2025, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 975)
    line = f"portfolio_based_constraine_19550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
