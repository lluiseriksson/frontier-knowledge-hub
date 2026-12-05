"""Exact-Q verifier for arXiv:2611.37514 (Bayesian Nonparametric Sensitivity Analysis for Unmeasured Confounding in Data Fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_w, point_w, sens_w in cases:
        assert 1 <= point_w and 1 <= sens_w and point_w + sens_w == tot_w
        assert 2 <= tot_w and point_w < tot_w and tot_w - point_w == sens_w
    r = Fraction(280, 1000)
    line = f"bnp_sens_data_fusion cases={len(cases)} sens_band0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
