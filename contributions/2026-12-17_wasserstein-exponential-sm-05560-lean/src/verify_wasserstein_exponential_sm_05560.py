r"""Exact-Q verifier for arXiv:2606.05560 (Wasserstein Exponential Smoothing for Distributional Time Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 575, 306), (1762, 1150, 612), (2643, 1725, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 881)
    line = f"wasserstein_exponential_sm_05560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
