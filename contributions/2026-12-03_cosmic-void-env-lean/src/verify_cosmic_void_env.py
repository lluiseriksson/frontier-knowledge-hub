"""Exact-Q audit for arXiv:2612.04198 (Jorge F. Bustillos, Carlos M. Correa, Dante J. Paz, Andres N. Ruiz, Alvaro R. Schachner et al.):
The importance of void environment in cosmological statistics: A comparison across different void definitions:
exact rational verification of the continuous void-environment overdensity parameter
Delta_env = (rho_env - rho_bar) / rho_bar = rho_env / rho_bar - 1:
1. Lower physical vacuum floor Delta_env >= -1 (since rho_env >= 0);
2. Exact void-in-void (Delta_env < 0 <-> rho_env < rho_bar) vs void-in-cloud (Delta_env > 0 <-> rho_env > rho_bar) dichotomy!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    rho_bar = Fraction(10)
    for rho_env in (Fraction(0), Fraction(4), Fraction(10), Fraction(15), Fraction(25)):
        d_env = (rho_env - rho_bar) / rho_bar
        assert d_env >= -1
        assert (d_env < 0) == (rho_env < rho_bar)
        assert (d_env == 0) == (rho_env == rho_bar)
        assert (d_env > 0) == (rho_env > rho_bar)
    checks.append("cosmic_void_env:vacuum_floor_and_trichotomy=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COSMIC_VOID_ENV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
