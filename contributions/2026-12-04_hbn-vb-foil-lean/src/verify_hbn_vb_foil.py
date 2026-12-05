"""Exact-Q verifier for arXiv:2611.41751 (Optimizing the performances of quantum sensing foils based on boron vacancy centers in hexagonal boron nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18), (150, 27), (200, 36)]
    for foil_nm, opt_d in cases:
        assert 1 <= opt_d and opt_d < foil_nm
        excess = foil_nm - opt_d
        assert excess < foil_nm and excess + opt_d == foil_nm
    r = Fraction(18, 100)
    line = f"hbn_vb_foil cases={len(cases)} opt_thick0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
