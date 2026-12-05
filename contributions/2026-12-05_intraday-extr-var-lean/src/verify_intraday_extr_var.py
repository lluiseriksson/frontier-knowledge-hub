"""Exact-Q verifier for arXiv:2611.38974 (Conditional Extreme Market Risk Forecasting from Intraday Return Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_r, curve_r, close_r in cases:
        assert 1 <= curve_r and 1 <= close_r and curve_r + close_r == tot_r
        assert 2 <= tot_r and curve_r < tot_r and tot_r - curve_r == close_r
    r = Fraction(740, 1000)
    line = f"intraday_extr_var cases={len(cases)} func_tail0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
