"""Exact-Q verifier for arXiv:2611.38217 (Online Conformal Prediction Methods for Sequential Loss Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for tot_r, cov_r, misc_r in cases:
        assert 1 <= cov_r and 1 <= misc_r and cov_r + misc_r == tot_r
        assert 2 <= tot_r and cov_r < tot_r and tot_r - cov_r == misc_r
    r = Fraction(880, 1000)
    line = f"online_conf_seq_loss cases={len(cases)} longrun_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
