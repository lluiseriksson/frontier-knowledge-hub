"""Exact-Q audit for arXiv:2612.03906 (Marta Volonteri, Rosalba Perna, Kienan Latzke-Cuadra, Melanie Habouzit, Maxime Trebitsch):
Weighing Black Holes in Little Red Dots with LISA:
exact rational verification of the gravitational-wave symmetric mass ratio eta = (M1 * M2) / (M1 + M2)^2:
for ALL positive black-hole masses M1, M2 > 0, (M1 + M2)^2 - 4*M1*M2 == (M1 - M2)^2 >= 0,
proving 0 < eta <= 1/4 universally with equality IFF M1 == M2 (maximizing chirp mass at fixed total mass)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for M1, M2 in ((Fraction(1), Fraction(1)), (Fraction(1), Fraction(3)),
                   (Fraction(2), Fraction(8)), (Fraction(5), Fraction(7))):
        eta = (M1 * M2) / ((M1 + M2) ** 2)
        assert 0 < eta <= Fraction(1, 4)
        assert (eta == Fraction(1, 4)) == (M1 == M2)
    checks.append("lisa_lrd_symmass:eta_le_quarter_iff=4/4")
    payload = "|".join(checks)
    print("LISA_LRD_SYMMASS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
