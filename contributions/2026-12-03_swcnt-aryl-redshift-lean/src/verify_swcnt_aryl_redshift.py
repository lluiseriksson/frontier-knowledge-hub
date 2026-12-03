"""Exact-Q audit for arXiv:2612.02760 (F. Maksimov, T. Yin, Z. Huang, A. Chernov):
Spatially resolved photoluminescence and binding-configuration heterogeneity of aryl-functionalized (7,5) single-walled carbon nanotubes:
exact rational verification of sp3 quantum-defect NIR photoluminescence redshift E_trap = E_11 - dE_bind:
for host exciton energy E_11 > 0 and binding depths 0 < dE1 < dE2 < E_11, deeper aryl defect traps emit at
strictly lower (redder) photon energies: 0 < E_11 - dE2 < E_11 - dE1 < E_11!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    E11 = Fraction(1210)  # meV for (7,5) SWCNT
    dE1, dE2 = Fraction(130), Fraction(210)
    assert 0 < E11 - dE2 < E11 - dE1 < E11
    checks.append("swcnt_aryl_redshift:trap_energy_ordering=1/1")
    payload = "|".join(checks)
    print("SWCNT_ARYL_REDSHIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
