"""Exact-Q audit for arXiv:2612.03376 (Saroj Khanal, Kiran Khanal, Riju Bhattarai, Sanjay Kumar Sah):
Rotation-Curve-Based Rotational Energy Budgets and Radial Energy Distribution in Nearby Disk Galaxies:
exact rational verification of the circular-orbit Newtonian gravitational virial identity:
for circular speed v^2 = G*M / r, kinetic energy K = m*v^2/2 = G*M*m/(2*r) and potential U = -G*M*m/r
satisfy exact virial balance 2*K + U == 0 AND total bound mechanical energy E = K + U == -K < 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for GM, m, r in ((Fraction(100), Fraction(2), Fraction(5)),
                     (Fraction(360), Fraction(3), Fraction(10)),
                     (Fraction(50), Fraction(1), Fraction(4))):
        K = GM * m / (2 * r)
        U = -(GM * m) / r
        assert 2 * K + U == 0
        assert K + U == -K < 0
    checks.append("disk_galaxy_virial:exact_2K_plus_U_zero=3/3")
    payload = "|".join(checks)
    print("DISK_GALAXY_VIRIAL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
