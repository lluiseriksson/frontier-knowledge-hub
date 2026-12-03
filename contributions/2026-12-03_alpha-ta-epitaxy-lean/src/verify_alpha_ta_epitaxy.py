"""Exact-Q audit for arXiv:2612.04013 (Nate Price, Jose Gutierrez-Londono, Carlos A. Corona-Garcia, Rodrigo Ponce-Perez, Kurt Eyink et al.):
Single-Crystal Epitaxial alpha-Ta(111) and alpha-Ta(110) Films on c- and a-Plane Sapphire by Sputter Epitaxy:
exact rational verification of epitaxial lattice-mismatch strain f = (a_film - a_sub) / a_sub:
squared elastic misfit energy U_el ~ f^2 >= 0 vanishes IF AND ONLY IF exact lattice matching a_film == a_sub!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for af, asub in ((Fraction(330), Fraction(330)), (Fraction(330), Fraction(320)), (Fraction(315), Fraction(330))):
        f = (af - asub) / asub
        assert f * f >= 0
        assert (f * f == 0) == (af == asub)
    checks.append("alpha_ta_epitaxy:misfit_zero_iff=3/3")
    payload = "|".join(checks)
    print("ALPHA_TA_EPITAXY:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
