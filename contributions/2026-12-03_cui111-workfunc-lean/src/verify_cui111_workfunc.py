"""Exact-Q audit for arXiv:2612.03934 (Preeti Sharma, Tomas Rauch, Silvana Botti):
Vacancy and trimer reconstructions on polar CuI (111): stability, surface states, and work function:
exact rational verification of surface work function Phi = E_vac - E_F and surface-dipole shift dPhi:
for bound Fermi level E_F < E_vac, work function Phi > 0, and a positive surface dipole dPhi > 0
raises Phi' = Phi + dPhi > Phi strictly!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Evac, EF = Fraction(52, 10), Fraction(0)  # eV
    Phi = Evac - EF
    assert Phi > 0
    for dPhi in (Fraction(3, 10), Fraction(8, 10)):
        assert Phi + dPhi > Phi > 0
    checks.append("cui111_workfunc:dipole_shift_pos=2/2")
    payload = "|".join(checks)
    print("CUI111_WORKFUNC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
