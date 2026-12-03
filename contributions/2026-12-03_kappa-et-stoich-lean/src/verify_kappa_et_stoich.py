"""Exact-Q audit for arXiv:2612.03063 (Dita Puspita Sari, Arifa D. Agustin, Aulia A. Firdaus, Tsukasa Takahashi, Ishana Tupe et al.):
Crystal Structure and Molecular Charge of Two Crystal Morphologies of kappa-(ET)4Hg_{3-delta}X8 (X = Cl, Br):
exact rational verification of organic-superconductor charge-neutrality doping stoichiometry:
in (ET)_4 Hg_{3-delta} X_8 (Hg^{2+}, X^{-1}), total ET charge = 8 - 2*(3 - delta) = 2 + 2*delta,
so per-ET hole charge q_ET = (1 + delta) / 2 strictly exceeds half-filling (1/2) IFF delta > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for delta in (Fraction(0), Fraction(1, 10), Fraction(11, 100), Fraction(22, 100)):
        Q_tot = 8 - 2 * (3 - delta)
        q_et = Q_tot / 4
        assert q_et == (1 + delta) / 2
        assert (q_et > Fraction(1, 2)) == (delta > 0)
    checks.append("kappa_et_stoich:hole_doping_iff=4/4")
    payload = "|".join(checks)
    print("KAPPA_ET_STOICH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
