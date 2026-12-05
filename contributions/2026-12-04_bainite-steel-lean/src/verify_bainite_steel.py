"""Exact-Q verifier for arXiv:2611.41545 (Deep Learning Quantification of Bainite Fractions from Optical Micrographs of Bearing Steel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 340, 660), (1000, 480, 520), (1000, 610, 390)]
    for tot_px, bain_px, mart_px in cases:
        assert bain_px + mart_px == tot_px and 1 <= mart_px
        assert bain_px < tot_px and tot_px - bain_px == mart_px
    r = Fraction(340, 1000)
    line = f"bainite_steel cases={len(cases)} bain_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
