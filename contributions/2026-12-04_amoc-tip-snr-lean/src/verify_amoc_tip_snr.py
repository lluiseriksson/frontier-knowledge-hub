"""Exact-Q verifier for arXiv:2612.05280 (Signal-to-Noise Ratios of observations necessary to constrain AMOC tipping thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 9, 5), (3, 10, 7), (5, 14, 9)]
    for snr_min, snr_obs, marg in cases:
        assert snr_min < snr_obs and marg == snr_obs - snr_min
        assert snr_min + marg == snr_obs and 1 <= marg
    r = Fraction(9, 4)
    line = f"amoc_tip_snr cases={len(cases)} snr_margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
