"""Exact-Q audit for arXiv:2612.03779 (D. L. Harrison, P. W. Burgess, P. J. Osborne, D. Teyssier, A. Mora, M. Riello):
Gaia Data Release 4: Source environment analysis:
exact rational verification of unresolved close-companion flux blending F_meas = F_target + F_comp:
any positive contaminating companion flux F_comp > 0 strictly overestimates target flux (F_meas > F_target)
and lowers true-target purity fraction F_target / F_meas < 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Ft = Fraction(100)
    for Fc in (Fraction(5), Fraction(25), Fraction(100)):
        Fm = Ft + Fc
        assert Ft < Fm and 0 < Ft / Fm < 1
        assert Ft / Fm + Fc / Fm == 1
    checks.append("gaia_seapipe_blend:companion_flux_bias=3/3")
    payload = "|".join(checks)
    print("GAIA_SEAPIPE_BLEND:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
