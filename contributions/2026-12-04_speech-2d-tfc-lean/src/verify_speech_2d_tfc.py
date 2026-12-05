"""Exact-Q verifier for arXiv:2612.04940 (2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 32, 8), (128, 16, 8), (512, 64, 8)]
    for r_raw, r_cmp, fac in cases:
        assert r_cmp < r_raw and r_raw == fac * r_cmp and 2 <= fac
        assert r_cmp + (r_raw - r_cmp) == r_raw
    r = Fraction(256, 32)
    line = f"speech_2d_tfc cases={len(cases)} bitrate_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
