"""Exact-Q audit for arXiv:2612.01329 (Nina Zdravković, Jasper De Witte, Anja Ulrich, Margot Niels, Kevin Boon et al.):
Cryogenic Operation of a Micro-Transfer Printed Lithium Niobate Modulator:
exact rational verification of electro-optic half-wave voltage-length product V_pi = FOM / L:
for fixed material FOM > 0 (V*cm) at 4 K, lengthening modulation electrode (0 < L1 < L2)
STRICTLY lowers required half-wave drive voltage V_pi(L2) < V_pi(L1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    FOM = Fraction(3)  # V*cm
    for L1, L2 in ((Fraction(1, 2), Fraction(1)), (Fraction(1), Fraction(2)), (Fraction(1, 4), Fraction(1))):
        assert 0 < FOM / L2 < FOM / L1
    checks.append("cryo_ln_vpi:electrode_voltage_drop=3/3")
    payload = "|".join(checks)
    print("CRYO_LN_VPI:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
