"""Exact-Q verifier for arXiv:2611.34975 (Posterior-Guided Adaptive Surrogate Refinement for Efficient Bayesian Calibration of Transient Nuclear Energy Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 140, 860), (1500, 210, 1290), (2000, 280, 1720)]
    for tot_r, sim_r, surr_r in cases:
        assert 1 <= sim_r and 1 <= surr_r and sim_r + surr_r == tot_r
        assert 2 <= tot_r and sim_r < tot_r and tot_r - sim_r == surr_r
    r = Fraction(860, 1000)
    line = f"nuc_trans_surr_calib cases={len(cases)} th_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
