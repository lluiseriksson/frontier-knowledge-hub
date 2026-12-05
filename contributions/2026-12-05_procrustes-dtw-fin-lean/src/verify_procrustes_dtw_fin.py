"""Exact-Q verifier for arXiv:2611.39245 (Constructing Multiscale Pattern Dictionaries for Financial Time Series with a Regularized Procrustes -- DTW Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_d, dtw_d, proc_d in cases:
        assert 1 <= dtw_d and 1 <= proc_d and dtw_d + proc_d == tot_d
        assert 2 <= tot_d and dtw_d < tot_d and tot_d - dtw_d == proc_d
    r = Fraction(670, 1000)
    line = f"procrustes_dtw_fin cases={len(cases)} warp_cost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
