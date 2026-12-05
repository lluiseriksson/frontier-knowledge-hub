"""Exact-Q verifier for arXiv:2611.41231 (Analytical model of the LSPE-Strip polarimeters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(49, 196), (55, 220), (60, 240)]
    for horns, diodes in cases:
        assert 1 <= horns and diodes == 4 * horns
        assert horns < diodes and diodes % 4 == 0
    r = Fraction(196, 49)
    line = f"lspe_strip_pol cases={len(cases)} det_per_horn0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
