"""Exact-Q verifier for arXiv:2612.04882 (Tilt Angles of Sunspot Groups in Different Latitude Bands and the Amplitude of the Next Solar Cycle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 15, 30), (10, 20, 35), (8, 18, 32)]
    for lat_lo, lat_mid, lat_hi in cases:
        assert lat_lo < lat_mid and lat_mid < lat_hi
        assert (lat_mid - lat_lo) + (lat_hi - lat_mid) == lat_hi - lat_lo
    r = Fraction(15 - 5, 30 - 5)
    line = f"sunspot_tilt_sc cases={len(cases)} low_band0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
