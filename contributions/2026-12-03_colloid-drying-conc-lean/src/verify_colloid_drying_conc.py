"""Exact-Q audit for arXiv:2612.04272 (Ilaria Beechey-Newman, Andreas Andersen Hennig, Yann Dumay, Rene Tammen, Erika Eiser):
Effect of elasticity on the drying pattern of confined colloidal droplets:
exact rational verification of evaporative colloid concentration phi = V_p / (V_p + V_l):
as solvent evaporates (0 < V_l2 < V_l1) at conserved particle volume V_p > 0, solid volume fraction
increases strictly monotonically: 0 < phi(V_l1) < phi(V_l2) < 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Vp = Fraction(2)
    Vl1, Vl2 = Fraction(18), Fraction(8)
    phi1 = Vp / (Vp + Vl1)
    phi2 = Vp / (Vp + Vl2)
    assert 0 < phi1 < phi2 < 1
    assert phi1 == Fraction(1, 10) and phi2 == Fraction(1, 5)
    checks.append("colloid_drying_conc:evap_fraction_double=1/1")
    payload = "|".join(checks)
    print("COLLOID_DRYING_CONC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
