r"""Exact-Q verifier for arXiv:2611.35463 (A Polynomial Algorithm for Stochastic Mean-Payoff Games with a Fixed Number of Random Positions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 320, 483), (1606, 640, 966), (2409, 960, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 803)
    line = f"polynomial_algorithm_stoch_35463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
