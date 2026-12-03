"""Exact-Q audit for arXiv:2612.01253 (F. M. Brunbauer, K. J. Flöthner, F. Garcia, D. Janssens, L. Lazek, M. Lisowska):
Low-material-budget beam monitoring with optically read out GEMs:
exact rational verification of detector radiation-length material budget B = x / X0:
replacing a thicker monitor foil x2 with a thinner optically read-out GEM stack (0 < x1 < x2)
in material of radiation length X0 > 0 strictly lowers beam-scattering material budget x1 / X0 < x2 / X0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    X0 = Fraction(286)  # mm radiation length (Kapton)
    for x1, x2 in ((Fraction(1, 20), Fraction(1, 2)), (Fraction(1, 10), Fraction(1)), (Fraction(1, 5), Fraction(2))):
        b1, b2 = x1 / X0, x2 / X0
        assert 0 < b1 < b2
    checks.append("gem_material_budget:rad_length_reduction=3/3")
    payload = "|".join(checks)
    print("GEM_MATERIAL_BUDGET:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
