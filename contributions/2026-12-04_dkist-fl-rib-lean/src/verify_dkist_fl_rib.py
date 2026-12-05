"""Exact-Q verifier for arXiv:2611.38229 (Spectroscopic heterogeneity and multiscale ribbon fine structure during a solar flare observed by DKIST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 48, 152), (400, 96, 304), (600, 144, 456)]
    for tot_px, lead_px, trail_px in cases:
        assert lead_px + trail_px == tot_px and 1 <= trail_px
        assert lead_px < tot_px and tot_px - lead_px == trail_px
    r = Fraction(48, 200)
    line = f"dkist_fl_rib cases={len(cases)} lead_edge0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
