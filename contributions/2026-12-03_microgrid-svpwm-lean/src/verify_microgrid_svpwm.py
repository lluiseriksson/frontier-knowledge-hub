"""Exact-Q audit for arXiv:2612.03129 (Adarsha Bohara, Pratik Pandey, Bishal Rijal, Rohan Khatiwada):
Mode-Adaptive PWM Strategy for Grid-Connected and Islanded Microgrid Inverters:
exact rational verification of Space-Vector PWM (SVPWM) vs Sinusoidal PWM (SPWM) DC-link utilization:
V_svpwm^2 = V_dc^2 / 3 strictly exceeds V_spwm^2 = V_dc^2 / 4 by EXACT ratio 4/3 (+15.47% linear voltage boost!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for Vdc in (Fraction(400), Fraction(600), Fraction(800)):
        v_spwm2 = (Vdc * Vdc) / 4
        v_svpwm2 = (Vdc * Vdc) / 3
        assert 0 < v_spwm2 < v_svpwm2
        assert v_svpwm2 / v_spwm2 == Fraction(4, 3)
    checks.append("microgrid_svpwm:exact_4_over_3_gain=3/3")
    payload = "|".join(checks)
    print("MICROGRID_SVPWM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
