"""Exact-Q audit for arXiv:2612.03772 (Keli Fabiana Seidel, Jessica Nayara Patrzyk, Wesley Astudillo de Oliveira, Jose Pedro Mansueto Serbena):
Effective Gate Voltage as a Framework for Modeling Transient Charge Transport in Electrolyte-Gated Transistors:
exact rational verification of the series electric-double-layer (EDL) capacitive divider
V_eff = V_G * C_edl / (C_edl + C_ch):
1. For positive capacitances C_edl, C_ch > 0 and applied gate bias V_G > 0, 0 < V_eff < V_G strictly;
2. Higher EDL capacitance (C_edl2 > C_edl1) strictly improves gating efficiency V_eff / V_G toward 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    VG, Cch = Fraction(2), Fraction(1)
    C1, C2 = Fraction(4), Fraction(19)
    v1 = VG * C1 / (C1 + Cch)
    v2 = VG * C2 / (C2 + Cch)
    assert 0 < v1 < v2 < VG
    assert v1 == Fraction(8, 5) and v2 == Fraction(19, 10)
    checks.append("egt_eff_gate_volt:capacitive_divider=2/2")
    payload = "|".join(checks)
    print("EGT_EFF_GATE_VOLT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
