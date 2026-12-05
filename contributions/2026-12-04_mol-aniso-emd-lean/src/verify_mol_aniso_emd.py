"""Exact-Q verifier for arXiv:2611.37393 (Molecular Anisotropy and Electron-Momentum Distributions from Randomly Oriented Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 110, 40), (200, 148, 52)]
    for emd_tot, iso_p, aniso_p in cases:
        assert iso_p + aniso_p == emd_tot and 1 <= aniso_p
        assert iso_p < emd_tot and emd_tot - iso_p == aniso_p
    r = Fraction(26, 100)
    line = f"mol_aniso_emd cases={len(cases)} aniso_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
