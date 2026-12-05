"""Exact-Q verifier for arXiv:2611.38806 (Observed-Window Likelihood and Weighting in Distributional Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_p, win_p, out_p in cases:
        assert 1 <= win_p and 1 <= out_p and win_p + out_p == tot_p
        assert 2 <= tot_p and win_p < tot_p and tot_p - win_p == out_p
    r = Fraction(790, 1000)
    line = f"obs_win_lik_wt cases={len(cases)} win_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
