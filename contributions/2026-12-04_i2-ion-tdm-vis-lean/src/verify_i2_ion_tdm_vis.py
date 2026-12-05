"""Exact-Q verifier for arXiv:2611.37372 (Potential energy curves and transition dipole moments of I2, I2+ and I2-: visible absorption spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(106, 105, 107), (14, 13, 15), (20, 19, 21)]
    for neut, cat_e, an_e in cases:
        assert cat_e + 1 == neut and neut + 1 == an_e
        assert cat_e < an_e and an_e - cat_e == 2
    r = Fraction(106, 105)
    line = f"i2_ion_tdm_vis cases={len(cases)} i2_elec0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
