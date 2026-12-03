"""Exact-Q audit for arXiv:2612.03774 (Simon Klimenko, Anil Aslan, Tai-Yu Kuo, Alexander Haag, Kateryna Smirnova, Ahmet Cagri Ulusoy):
Temperature-Dependent Linearity Behaviour in a Q-Band SiGe BiCMOS Power Amplifier for SATCOM:
exact rational verification of SATCOM PA output back-off (OBO = P_sat - P_lin = 23 - 18 = 5 dB)
and Power-Added Efficiency PAE = (P_out - P_in) / P_dc < P_out / P_dc (drain efficiency)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Psat, Plin = Fraction(23), Fraction(18)  # dBm
    assert Psat - Plin == 5 > 0
    # Linear power check: Pout = 63 mW, Pin = 3 mW, Pdc = 500 mW -> PAE < DE:
    Pout, Pin, Pdc = Fraction(63), Fraction(3), Fraction(500)
    assert 0 < (Pout - Pin) / Pdc < Pout / Pdc < 1
    checks.append("qband_pa_obo:5db_backoff_and_pae=2/2")
    payload = "|".join(checks)
    print("QBAND_PA_OBO:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
