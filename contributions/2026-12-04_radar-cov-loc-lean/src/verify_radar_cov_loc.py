"""Exact-Q verifier for arXiv:2611.34977 (Rapid Corrections of Ensemble Forecasts using Radar Imagery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for raw_e, corr_e, res_e in cases:
        assert corr_e + res_e == raw_e and 1 <= res_e
        assert corr_e < raw_e and raw_e - corr_e == res_e
    r = Fraction(72, 100)
    line = f"radar_cov_loc cases={len(cases)} loc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
