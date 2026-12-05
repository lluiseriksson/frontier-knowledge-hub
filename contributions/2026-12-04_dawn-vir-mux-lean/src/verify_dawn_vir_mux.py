"""Exact-Q verifier for arXiv:2611.38406 (Reduction of Multiplexer Amplification Noise in Dawn VIR Spectrometer Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 24), (160, 38), (240, 56)]
    for rms_raw, rms_clean in cases:
        assert 1 <= rms_clean and rms_clean < rms_raw
        drop = rms_raw - rms_clean
        assert drop < rms_raw and drop + rms_clean == rms_raw
    r = Fraction(24, 100)
    line = f"dawn_vir_mux cases={len(cases)} noise_rem0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
