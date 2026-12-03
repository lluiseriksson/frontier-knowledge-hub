"""Exact-Q audit for arXiv:2612.04121 (Matthias Knodt, Stephan Kummel):
Identifying anchoring groups that are stable on the WO3 surface in aqueous environments:
exact rational verification of competitive aqueous displacement free energy dE_disp = E_ads(anchor) - E_ads(H2O):
with exothermic adsorption energies (negative E_ads), an anchoring group resists hydrolysis displacement
(dE_disp < 0) IF AND ONLY IF its binding magnitude |E_ads(anchor)| > |E_ads(H2O)|!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    E_water = Fraction(-9, 10)  # eV
    for E_anc, stable in ((Fraction(-18, 10), True), (Fraction(-12, 10), True), (Fraction(-5, 10), False)):
        assert (E_anc - E_water < 0) == stable == ((-E_anc) > (-E_water))
    checks.append("wo3_aqueous_anchor:displacement_iff=3/3")
    payload = "|".join(checks)
    print("WO3_AQUEOUS_ANCHOR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
