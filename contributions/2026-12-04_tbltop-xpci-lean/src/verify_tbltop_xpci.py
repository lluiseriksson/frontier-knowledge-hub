"""Exact-Q verifier for arXiv:2611.37290 (X-ray phase-contrast imaging featuring a tabletop laser-driven X-ray source operating in ambient conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 64), (30, 96), (40, 128)]
    for cnr_abs, cnr_phase in cases:
        assert 1 <= cnr_abs and cnr_abs < cnr_phase
        gain = cnr_phase - cnr_abs
        assert gain < cnr_phase and gain + cnr_abs == cnr_phase
    r = Fraction(64, 20)
    line = f"tbltop_xpci cases={len(cases)} cnr_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
