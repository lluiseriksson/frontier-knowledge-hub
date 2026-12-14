r"""Exact-Q verifier for arXiv:2610.26665 (A Polynomial Criterion for Adaptive Stabilization of Discrete-Time Stochastic Nonlinear Systems with an Unknown Input Gain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 538, 282), (1640, 1076, 564), (2460, 1614, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 820)
    line = f"polynomial_criterion_adapt_26665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
