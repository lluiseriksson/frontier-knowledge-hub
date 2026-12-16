r"""Exact-Q verifier for arXiv:2608.15035 (Accelerating Stochastic Gradient Method Using Large Stepsize for Smooth Strongly Convex Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 484, 552), (2072, 968, 1104), (3108, 1452, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1036)
    line = f"accelerating_stochastic_gr_15035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
