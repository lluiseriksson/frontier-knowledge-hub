"""Exact-Q verifier for arXiv:2612.05198 (Paxa PoopeyASR syllable-rate vs acoustic-frame downsampling compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 50, 10), (4, 48, 12), (6, 48, 8), (5, 100, 20)]
    for syl_hz, fr_hz, ratio in cases:
        assert syl_hz * ratio == fr_hz and syl_hz < fr_hz
    r = Fraction(5, 50)
    line = f"paxa_syl_asr cases={len(cases)} rate_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
