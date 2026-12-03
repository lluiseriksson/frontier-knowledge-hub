"""Exact-Q audit for arXiv:2612.02812 (V. Zharkova, I. Vasilieva):
How constant is solar radiation over the millennia:
exact rational verification of inverse-square Total Solar Irradiance TSI(r) = L / (4 * pi * r^2):
at perihelion (r_p < r_a aphelion), Earth receives strictly higher solar irradiance: TSI(r_a) < TSI(r_p)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    S0 = Fraction(1361)  # W/m^2 at 1 AU
    rp, ra = Fraction(983, 1000), Fraction(1017, 1000)
    TSI_p = S0 / (rp * rp)
    TSI_a = S0 / (ra * ra)
    assert 0 < TSI_a < S0 < TSI_p
    checks.append("solar_tsi_invsq:perihelion_gt_aphelion=1/1")
    payload = "|".join(checks)
    print("SOLAR_TSI_INVSQ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
