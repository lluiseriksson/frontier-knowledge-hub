"""Exact-Q audit for arXiv:2612.03724 (P. A. Palicio, A. Recio-Blanco, P. de Laverny, C. Navarrete, C. Ordenovic, N. Nardetto):
Gaia Data Release 4: The General Stellar Parametriser from Spectroscopy (GSP-Spec):
exact rational verification of spectroscopic resolving power R = lam / dlam:
at identical wavelength lam = 8500 A, Gaia RVS high resolution (R = 11500) resolves strictly narrower
spectral lines dlam_rvs < dlam_bprp than low-resolution BP/RP (R = 100)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lam = Fraction(8500)
    d_rvs = lam / Fraction(11500)
    d_low = lam / Fraction(100)
    assert 0 < d_rvs < d_low
    assert d_low / d_rvs == 115
    checks.append("gaia_gspspec_res:rvs_115x_finer=1/1")
    payload = "|".join(checks)
    print("GAIA_GSPSPEC_RES:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
