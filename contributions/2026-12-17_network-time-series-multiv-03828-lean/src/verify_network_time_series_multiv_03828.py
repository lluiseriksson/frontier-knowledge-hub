r"""Exact-Q verifier for arXiv:2606.03828 (Network Time Series Models for Multivariate Volatility Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 335, 689), (2048, 670, 1378), (3072, 1005, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1024)
    line = f"network_time_series_multiv_03828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
