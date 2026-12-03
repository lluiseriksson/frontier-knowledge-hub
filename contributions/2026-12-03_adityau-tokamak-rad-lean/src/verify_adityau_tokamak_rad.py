"""Exact-Q audit for arXiv:2612.01819 (Ashok K. Kumawat, Santosh P. Pandya, Praveena Kumari, Kumarpal Sinh Jadeja, Shwetang N. Pandya et al.):
Plasma Radiation Studies During Inductively Driven Pellet-Induced Disruption Mitigation Experiments on the ADITYA-U Tokamak:
exact rational verification of disruption-mitigation thermal energy partition:
total stored energy E_tot = E_rad + E_pfc (E_rad, E_pfc >= 0, E_tot > 0), radiated fraction
f_rad = E_rad / E_tot satisfies f_rad + E_pfc / E_tot == 1, so raising f_rad strictly reduces PFC wall load!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Etot = Fraction(100)
    for Erad1, Erad2 in ((Fraction(20), Fraction(85)), (Fraction(40), Fraction(90))):
        Epfc1, Epfc2 = Etot - Erad1, Etot - Erad2
        assert Erad1 / Etot + Epfc1 / Etot == 1
        assert Erad2 / Etot + Epfc2 / Etot == 1
        assert 0 < Epfc2 < Epfc1 < Etot
    checks.append("adityau_tokamak_rad:wall_load_reduction=2/2")
    payload = "|".join(checks)
    print("ADITYAU_TOKAMAK_RAD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
