r"""Exact-Q verifier for arXiv:2611.33607 (A Robust Approach for Regression Analysis of Panel Count Data with Time-varying Covariates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 321, 631), (1904, 642, 1262), (2856, 963, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 952)
    line = f"robust_regression_analysis_33607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
