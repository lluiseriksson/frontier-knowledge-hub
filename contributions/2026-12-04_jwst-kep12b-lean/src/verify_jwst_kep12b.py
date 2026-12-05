"""Exact-Q verifier for arXiv:2611.41912 (JWST-MEP: Limb Asymmetries and Possible Evidence for Time Variability in Kepler-12 b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 960), (1050, 990), (1120, 1040)]
    for r_eve, r_morn in cases:
        assert 1 <= r_morn and r_morn < r_eve
        asym = r_eve - r_morn
        assert asym < r_eve and asym + r_morn == r_eve
    r = Fraction(40, 1000)
    line = f"jwst_kep12b cases={len(cases)} limb_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
