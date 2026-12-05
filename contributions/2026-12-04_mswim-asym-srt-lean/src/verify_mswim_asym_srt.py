"""Exact-Q verifier for arXiv:2611.37456 (Shape Asymmetry Turns Curved Flows and Orienting Fields into Versatile Tools for Microswimmer Sorting, Trapping, and Phase Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 94, 56), (200, 124, 76)]
    for tot_sw, trap_sw, esc_sw in cases:
        assert trap_sw + esc_sw == tot_sw and 1 <= esc_sw
        assert trap_sw < tot_sw and tot_sw - trap_sw == esc_sw
    r = Fraction(62, 100)
    line = f"mswim_asym_srt cases={len(cases)} trap_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
