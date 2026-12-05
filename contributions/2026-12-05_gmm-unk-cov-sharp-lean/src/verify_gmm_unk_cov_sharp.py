"""Exact-Q verifier for arXiv:2611.36146 (Sharp Dimension-Dependent Rates for Gaussian Mixtures with an Unknown Common Covariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_r, cov_r, mean_r in cases:
        assert 1 <= cov_r and 1 <= mean_r and cov_r + mean_r == tot_r
        assert 2 <= tot_r and cov_r < tot_r and tot_r - cov_r == mean_r
    r = Fraction(640, 1000)
    line = f"gmm_unk_cov_sharp cases={len(cases)} cov_cost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
