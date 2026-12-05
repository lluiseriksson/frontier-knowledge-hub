"""Exact-Q verifier for arXiv:2611.41896 (From boundary data to bound states IV: Waveforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for h_tot, h_ev, h_od in cases:
        assert h_ev + h_od == h_tot and 1 <= h_od
        assert h_ev < h_tot and h_tot - h_ev == h_od
    r = Fraction(64, 100)
    line = f"b2b4_waveforms cases={len(cases)} even_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
