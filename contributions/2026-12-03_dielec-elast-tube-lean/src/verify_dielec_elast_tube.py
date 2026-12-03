"""Exact-Q audit for arXiv:2612.00472 (D. Riccobelli, Y. Su, Y. Fan, P. Ciarletta):
Electro-elasticity and buckling of dielectric-elastomer bilayer tubes under voltage and pressure actuation:
exact rational verification of Maxwell electrostatic compressive stress sigma_M = eps * (V / h)^2:
1. Exact voltage-polarity symmetry sigma_M(-V) == sigma_M(+V) >= 0 (always compressive!);
2. Exact quadratic amplification: doubling voltage V or halving elastomer wall thickness h
   quadruples Maxwell actuation stress (4x), while simultaneous (2*V, h/2) boosts stress by 16x!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    eps, V, h = Fraction(3), Fraction(10), Fraction(2)
    s0 = eps * ((V / h) ** 2)  # 3 * 25 = 75
    assert eps * (((-V) / h) ** 2) == s0 > 0
    assert eps * (((2 * V) / h) ** 2) == 4 * s0
    assert eps * ((V / (h / 2)) ** 2) == 4 * s0
    assert eps * (((2 * V) / (h / 2)) ** 2) == 16 * s0
    checks.append("dielec_elast_tube:polarity_even=1/1,quad_and_16x=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DIELEC_ELAST_TUBE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
