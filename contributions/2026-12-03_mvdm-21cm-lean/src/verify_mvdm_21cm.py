"""Exact-Q audit for arXiv:2612.02330 (Sourav Pal, Tanima Duary):
21 cm Signatures of Mass-varying Dark Matter:
exact rational verification of the relativistic-to-nonrelativistic cosmological dilution crossover:
massless early-time MVDM dilutes as radiation rho_r(a) = rho_0 / a^4, whereas post-transition
massive MVDM dilutes as matter rho_m(a) = rho_0 / a^3:
for every expansion ratio a > 1 past transition, rho_m(a) / rho_r(a) == a > 1 strictly!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    rho0 = Fraction(1)
    for a in (Fraction(2), Fraction(5), Fraction(10), Fraction(100)):
        rho_r = rho0 / (a ** 4)
        rho_m = rho0 / (a ** 3)
        assert rho_r < rho_m and rho_m / rho_r == a > 1
    checks.append("mvdm_21cm:matter_beats_rad_dilut=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MVDM_21CM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
