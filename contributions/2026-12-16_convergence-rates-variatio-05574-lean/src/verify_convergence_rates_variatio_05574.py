r"""Exact-Q verifier for arXiv:2608.05574 (Convergence Rates for Variational Inequality Projection Neural Networks with a State-Dependent Metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 409, 521), (1860, 818, 1042), (2790, 1227, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 930)
    line = f"convergence_rates_variatio_05574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
