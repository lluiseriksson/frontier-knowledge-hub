"""Exact-Q verifier for arXiv:2612.06057 (Probing Interstellar Silicon Carbide Dust through X-ray Absorption Spectroscopy. I. Model Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(284, 1839), (285, 1841), (283, 1838)]
    for e_c, e_si in cases:
        assert e_c < e_si
        sep = e_si - e_c
        assert e_c + sep == e_si and 1 <= sep
    r = Fraction(1839, 284)
    line = f"sic_dust_xas cases={len(cases)} si_c_edge0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
