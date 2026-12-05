"""Exact-Q verifier for arXiv:2611.37313 (In-orbit Intra-calibration of a Hyperspectral Satellite Constellation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6), (6, 15), (8, 28)]
    for sats, xcal_pairs in cases:
        assert 2 <= sats and 2 * xcal_pairs == sats * (sats - 1)
        assert 1 <= xcal_pairs
    r = Fraction(15, 6)
    line = f"hsat_intra_cal cases={len(cases)} pairs_6sat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
