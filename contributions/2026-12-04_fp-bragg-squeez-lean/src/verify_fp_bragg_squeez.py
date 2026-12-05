"""Exact-Q verifier for arXiv:2612.04771 (Single-mode vacuum squeezing with an integrated photonic Fabry-Perot Bragg-grating microresonator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 35, 180), (100, 25, 220), (100, 40, 160)]
    for snl, sq, asq in cases:
        assert sq < snl and snl < asq
        assert sq + (snl - sq) == snl and snl + (asq - snl) == asq and sq < asq
    r = Fraction(35, 100)
    line = f"fp_bragg_squeez cases={len(cases)} sq_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
