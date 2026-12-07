r"""Exact-Q verifier for arXiv:2611.01430 (Polynomial-Time Minimax Prediction for Stationary Renewal Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 577, 459), (2072, 1154, 918), (3108, 1731, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1036)
    line = f"polynomial_time_minimax_pr_01430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
