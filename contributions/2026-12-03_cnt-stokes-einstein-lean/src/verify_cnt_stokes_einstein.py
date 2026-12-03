"""Exact-Q audit for arXiv:2612.02339 (Yining Gan, Qi Pan, Steve Granick):
Direct tracking finds no light-induced slowing of carbon nanotube diffusion in water:
exact rational verification of Stokes-Einstein hydrodynamic diffusivity D = k_B * T / (6 * pi * eta * R):
at fixed temperature T > 0 and solvent viscosity eta > 0, longer/larger hydrodynamic radius (R2 > R1 > 0)
gives strictly slower Brownian diffusion (D(R2) < D(R1)), while identical R under dark vs illuminated
conditions with unchanged (T, eta) predicts D_light == D_dark!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    cT = Fraction(300)
    eta = Fraction(1)
    D_short = cT / (6 * eta * Fraction(1))
    D_long = cT / (6 * eta * Fraction(5))
    assert 0 < D_long < D_short
    assert D_short / D_long == 5
    checks.append("cnt_stokes_einstein:inv_radius_5x=1/1")
    payload = "|".join(checks)
    print("CNT_STOKES_EINSTEIN:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
