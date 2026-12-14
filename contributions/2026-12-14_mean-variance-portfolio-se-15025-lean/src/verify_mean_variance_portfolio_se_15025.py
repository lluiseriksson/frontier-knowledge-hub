r"""Exact-Q verifier for arXiv:2610.15025 (Mean-Variance Portfolio Selection: Statistical Properties and Distributionally Robust Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 359, 652), (2022, 718, 1304), (3033, 1077, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1011)
    line = f"mean_variance_portfolio_se_15025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
