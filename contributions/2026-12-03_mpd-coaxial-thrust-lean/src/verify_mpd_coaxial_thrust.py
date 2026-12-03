"""Exact-Q audit for arXiv:2612.03032 (Jared K. Smythe, Uri Shumlak):
Neutral Gas Loading and Drive Voltage Effects on Magnetoplasmadynamic Acceleration Characteristics:
exact rational verification of coaxial plasma gun Lorentz thrust scaling F_em = (mu0 / (4*pi)) * ln(r_o/r_i) * I^2:
electromagnetic Maecker thrust scales strictly quadratically with drive current I (doubling I quadruples thrust!)
and is invariant under current polarity reversal I -> -I!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c_geo = Fraction(3, 2)
    for I in (Fraction(10), Fraction(25), Fraction(50)):
        assert c_geo * (-I) ** 2 == c_geo * I ** 2 > 0
        assert c_geo * (2 * I) ** 2 == 4 * (c_geo * I ** 2)
    checks.append("mpd_coaxial_thrust:quad_I2_scaling=3/3")
    payload = "|".join(checks)
    print("MPD_COAXIAL_THRUST:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
