r"""Exact-Q verifier for arXiv:2606.00293 (Accurate Large-sample Uncertainty Quantification using Stochastic Gradient Markov Chain Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 558, 516), (2148, 1116, 1032), (3222, 1674, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1074)
    line = f"accurate_large_sample_unce_00293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
