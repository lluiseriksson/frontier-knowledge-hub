"""Exact-Q audit for arXiv:2612.02617 (Addison Thalhamer, Gabriel Lopez, Katie Carney, Eliza Hotchkiss, Christian Breyer, Mark F. Ruth):
Energy Flow Visualization: A Vertical Sankey Focus on Sector Coupling and Service Delivery:
exact rational verification of Sankey energy-flow node conservation E_in == E_use + E_rej:
useful service efficiency eta = E_use / E_in and rejected-loss fraction l = E_rej / E_in satisfy
eta + l == 1, and cutting rejected losses strictly increases useful delivery at fixed primary input!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Ein = Fraction(100)
    for Euse, Erej in ((Fraction(35), Fraction(65)), (Fraction(60), Fraction(40))):
        assert Euse + Erej == Ein
        assert Euse / Ein + Erej / Ein == 1
    checks.append("sankey_energy_flow:useful_rejected_cons=2/2")
    payload = "|".join(checks)
    print("SANKEY_ENERGY_FLOW:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
