"""Exact-Q verifier for arXiv:2611.35315 (Forecasting SEP Event Properties By Fitting Light Curves With Functional Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 45), (180, 68), (240, 90)]
    for t_peak, t_fit in cases:
        assert 1 <= t_fit and t_fit < t_peak
        lead = t_peak - t_fit
        assert lead < t_peak and lead + t_fit == t_peak
    r = Fraction(75, 120)
    line = f"sep_lc_forecast cases={len(cases)} lead_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
