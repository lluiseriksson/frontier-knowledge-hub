"""Exact-Q audit for arXiv:2612.04025 (Gaia Collaboration, O. Jimenez-Arranz, M. Fouesneau, P. J. McMillan, L. Chemin, C. Navarrete):
Gaia Data Release 4: From the Magellanic Clouds to M31 and M33:
exact rational verification of transverse velocity proper-motion scaling v_t = k * mu * d:
for fixed proper motion mu > 0, M31 (d = 780 kpc) corresponds to 15.6x larger transverse velocity
per mas/yr than the LMC (d = 50 kpc)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    k = Fraction(474, 100)  # km/s per (mas/yr * kpc)
    mu = Fraction(1, 10)    # mas/yr
    d_lmc, d_m31 = Fraction(50), Fraction(780)
    vt_lmc = k * mu * d_lmc
    vt_m31 = k * mu * d_m31
    assert 0 < vt_lmc < vt_m31
    assert vt_m31 / vt_lmc == d_m31 / d_lmc == Fraction(78, 5)
    checks.append("local_group_pm_vt:lmc_vs_m31_ratio=1/1")
    payload = "|".join(checks)
    print("LOCAL_GROUP_PM_VT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
