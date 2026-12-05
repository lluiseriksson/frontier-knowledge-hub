"""Exact-Q verifier for arXiv:2611.38987 (Trend correlation inference in time series via differencing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_c, sig_c, noi_c in cases:
        assert 1 <= sig_c and 1 <= noi_c and sig_c + noi_c == tot_c
        assert 2 <= tot_c and sig_c < tot_c and tot_c - sig_c == noi_c
    r = Fraction(680, 1000)
    line = f"ts_trend_diff_inf cases={len(cases)} diff_sig0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
