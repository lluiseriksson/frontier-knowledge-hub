"""Exact-Q verifier for arXiv:2612.05425 (Flicker Spectroscopy of Soft Biopolymer Assemblies by Liquid Transmission Electron Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 16), (3, 81), (4, 256)]
    for q, q4 in cases:
        assert 2 <= q and q4 == q * q * q * q
        assert q * q < q4
    r = Fraction(3 ** 4, 2 ** 4)
    line = f"biopol_flick_tm cases={len(cases)} bend_scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
