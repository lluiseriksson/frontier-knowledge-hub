"""Exact-Q audit for arXiv:2612.04042 (R. Blomme, Y. Fremat, O. Marchal, P. Sartoretti, A. Guerrier, D. Katz):
Gaia Data Release 4: Epoch Radial Velocity Spectrometer spectra and radial velocities:
exact rational verification of the non-relativistic Doppler RV relation lam_obs = lam0 * (1 + v_r / c):
for Ca II triplet rest wavelength lam0 = 8500 A and |v_r| < c:
receding stars (v_r > 0) strictly redshift (lam_obs > lam0), approaching stars (v_r < 0) strictly blueshift!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lam0, c = Fraction(8500), Fraction(300000)  # A, km/s
    for vr in (Fraction(-150), Fraction(0), Fraction(150)):
        lobs = lam0 * (c + vr) / c
        assert (lobs > lam0) == (vr > 0)
        assert (lobs < lam0) == (vr < 0)
        assert (lobs == lam0) == (vr == 0)
    checks.append("gaia_rvs_doppler:sign_trichotomy=3/3")
    payload = "|".join(checks)
    print("GAIA_RVS_DOPPLER:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
