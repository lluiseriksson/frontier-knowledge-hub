"""Exact-Q audit for arXiv:2612.02625 (Nico Cappelluti, Hollis B. Akins, Naomi F. Carl, Caitlin M. Casey, Francesca Civano, Andreas L. Faisst):
A Chandra-selected, dust-reddened broad-line AGN at z=5.919 in COSMOS-Web:
exact rational verification of cosmological redshift wavelength stretching lam_obs = (1 + z) * lam_emit:
at z = 5919/1000 (ADRIANO in COSMOS-Web), 1 + z = 6919/1000 > 1 stretches every rest-frame UV/optical
emission line strictly redward (lam_obs > 6 * lam_emit)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    z = Fraction(5919, 1000)
    for le in (Fraction(1216), Fraction(1549), Fraction(6563)):  # Ly-a, C IV, H-a (Angstrom)
        lo = (1 + z) * le
        assert lo > 6 * le > le
    checks.append("cosmos_z5919:redshift_stretch_6x=3/3")
    payload = "|".join(checks)
    print("COSMOS_Z5919:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
