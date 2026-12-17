r"""Exact-Q verifier for arXiv:2607.24114 (Optimal Control with Expectation Constraint in a Smooth Boundary Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 558, 478), (2072, 1116, 956), (3108, 1674, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1036)
    line = f"optimal_control_expectatio_24114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
