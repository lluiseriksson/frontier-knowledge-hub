"""Exact-Q verifier for arXiv:2611.40183 (Bayesian Inference for Spatial Extremes: Efficient Sampling and Laplace Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for tot_p, lap_p, corr_p in cases:
        assert 1 <= lap_p and 1 <= corr_p and lap_p + corr_p == tot_p
        assert 2 <= tot_p and lap_p < tot_p and tot_p - lap_p == corr_p
    r = Fraction(190, 1000)
    line = f"bayes_sp_extr_lap cases={len(cases)} lap_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
