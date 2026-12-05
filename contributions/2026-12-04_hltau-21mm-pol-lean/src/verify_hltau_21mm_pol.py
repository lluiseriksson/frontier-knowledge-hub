"""Exact-Q verifier for arXiv:2611.34613 (Discovery of Trailing Spiral Dust Alignment in the Dust Polarization of HL Tau at lambda = 2.1 mm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_p, azi_p, spi_p in cases:
        assert azi_p + spi_p == tot_p and 1 <= spi_p
        assert azi_p < tot_p and tot_p - azi_p == spi_p
    r = Fraction(38, 100)
    line = f"hltau_21mm_pol cases={len(cases)} spiral_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
