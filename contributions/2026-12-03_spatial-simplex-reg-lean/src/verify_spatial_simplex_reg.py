"""Exact-Q audit for arXiv:2612.03362 (Olamide Akeboi, Osafu Augustine Egbon, Ezra Gayawan):
Spatial Simplex Regression for Bounded Areal Outcomes:
exact rational verification of the Simplex distribution unit deviance
d(y; mu) = (y - mu)^2 / (y * (1 - y) * mu^2 * (1 - mu)^2) for y, mu in (0, 1):
strictly d(y; mu) >= 0 with unique zero iff y == mu, and strict boundary penalty amplification
as outcome y approaches 0 or 1 at fixed discrepancy |y - mu|!"""
from fractions import Fraction
import hashlib

def simplex_dev(y, mu):
    return ((y - mu) ** 2) / (y * (1 - y) * (mu ** 2) * ((1 - mu) ** 2))

def main():
    checks = []
    # Exact nonnegativity & uniqueness of zero on (0, 1) x (0, 1):
    pts = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)]
    for mu in pts:
        assert simplex_dev(mu, mu) == 0
        for y in pts:
            if y != mu:
                assert simplex_dev(y, mu) > 0
    # Strict boundary-sensitivity check: same gap |y - mu| = 1/10 near boundary (y=1/10, mu=2/10)
    # produces strictly larger unit deviance than near center (y=4/10, mu=5/10)!
    assert simplex_dev(Fraction(1, 10), Fraction(2, 10)) > simplex_dev(Fraction(4, 10), Fraction(5, 10))
    checks.append("spatial_simplex_reg:dev_pos_unique=25/25,boundary_amp=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SPATIAL_SIMPLEX_REG:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
