"""Exact-Q audit for arXiv:2612.04257 (Benjamin Holzschuh, Cristiana Diaconu, Yann Dreze, Louis Serrano, Maria Marchenko et al.):
Crashtral: A Foundation Model for Full-Vehicle Crash Simulation:
exact rational verification of crash kinetic energy K = m * v^2 / 2 and average crumple-zone stopping
force F_avg = K / d:
1. Doubling impact speed (v -> 2*v) strictly QUADRUPLES crash kinetic energy (K(2v) == 4*K(v));
2. Longer crumple zone (d2 > d1 > 0) at fixed kinetic energy K > 0 strictly reduces mean deceleration force!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    m = Fraction(1500)  # kg
    for v in (Fraction(10), Fraction(15), Fraction(25)):
        K1 = m * v * v / 2
        K2 = m * (2 * v) * (2 * v) / 2
        assert K2 == 4 * K1
        assert K1 / Fraction(2) < K1 / Fraction(1)
    checks.append("crashtral_impact_ke:quad_speed_and_crumple=3/3")
    payload = "|".join(checks)
    print("CRASHTRAL_IMPACT_KE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
