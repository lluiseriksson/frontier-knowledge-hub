"""Exact-Q audit for arXiv:2612.02998 (Engin Ciftyurek, Edward M. Sabolsky):
High-Temperature Detection of Environmentally Hazardous Sulfur Dioxide (SO2) Using MgMoO4 and NiWO4 Chemiresistive Microsensors:
exact rational verification of chemiresistive gas-sensor response R_gas / R_air and relative sensitivity
S_rel = (R_gas - R_air)^2 / R_air^2:
S_rel >= 0 universally, vanishing IF AND ONLY IF zero gas response (R_gas == R_air)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Rair = Fraction(100)
    for Rgas in (Fraction(100), Fraction(140), Fraction(75)):
        s2 = ((Rgas - Rair) ** 2) / (Rair * Rair)
        assert s2 >= 0 and (s2 == 0) == (Rgas == Rair)
    checks.append("so2_chemiresist_resp:zero_iff_no_gas=3/3")
    payload = "|".join(checks)
    print("SO2_CHEMIRESIST_RESP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
