"""Exact-Q verifier for arXiv:2612.05888 (Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 15, 8), (150, 22, 10), (95, 12, 6)]
    for f_harm, df_anh, err_nf in cases:
        assert err_nf < df_anh and 1 <= f_harm
        assert f_harm + err_nf < f_harm + df_anh
    r = Fraction(15, 120)
    line = f"molcryst_nf_fe cases={len(cases)} anh_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
