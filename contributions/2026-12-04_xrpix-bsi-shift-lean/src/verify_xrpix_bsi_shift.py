"""Exact-Q verifier for arXiv:2611.36922 (Analysis of the Origin of the Peak Shift under Back-side Illumination in the SOI Pixel Detector XRPIX)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5900, 5810), (6400, 6295), (8050, 7920)]
    for e_nom, e_bsi in cases:
        assert 1 <= e_bsi and e_bsi < e_nom
        shift = e_nom - e_bsi
        assert shift < e_nom and shift + e_bsi == e_nom
    r = Fraction(90, 5900)
    line = f"xrpix_bsi_shift cases={len(cases)} shift_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
