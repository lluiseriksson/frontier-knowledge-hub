"""Exact-Q audit for arXiv:2612.04001 (Lukas Hildebrandt, Davide Fedele, Sebastian Wolf):
Potential detection of embedded planets with circumplanetary disks in the near- to mid-infrared, from VLT/ERIS to ELT/METIS:
exact rational verification of diffraction-limited angular resolution theta = c_A * lam / D:
at identical observing wavelength lam > 0, upgrading from VLT (D = 8 m) to ELT (D = 39 m)
strictly sharpens angular resolution by factor 39/8 = 4.875x!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    cA = Fraction(122, 100)
    lam = Fraction(4)  # um
    th_vlt = cA * lam / Fraction(8)
    th_elt = cA * lam / Fraction(39)
    assert 0 < th_elt < th_vlt
    assert th_vlt / th_elt == Fraction(39, 8)
    checks.append("elt_metis_difflim:aperture_gain_39_8=1/1")
    payload = "|".join(checks)
    print("ELT_METIS_DIFFLIM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
