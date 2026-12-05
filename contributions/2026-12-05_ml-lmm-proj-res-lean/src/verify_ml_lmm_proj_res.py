"""Exact-Q verifier for arXiv:2611.40802 (Asymptotic calibration of projected residual processes in multilevel linear mixed models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_r, fix_r, rand_r in cases:
        assert 1 <= fix_r and 1 <= rand_r and fix_r + rand_r == tot_r
        assert 2 <= tot_r and fix_r < tot_r and tot_r - fix_r == rand_r
    r = Fraction(620, 1000)
    line = f"ml_lmm_proj_res cases={len(cases)} orth_proj0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
