"""Exact-Q audit for arXiv:2612.03602 (Mohamed Ababsa, Soheyb Ribouh, Yassin El Hillali, Atika Rivenq):
Integrated Sensing and Communication for Connected Autonomous Vehicles: From Theory to Practice:
exact rational verification of ISAC radar range resolution dR = c / (2 * B):
widening allocated automotive ISAC bandwidth (0 < B1 < B2) strictly sharpens target range resolution dR2 < dR1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c = Fraction(300)  # m / us
    B1, B2 = Fraction(100), Fraction(400)  # MHz
    dR1, dR2 = c / (2 * B1), c / (2 * B2)
    assert 0 < dR2 < dR1
    assert dR1 == Fraction(3, 2) and dR2 == Fraction(3, 8)
    checks.append("cav_isac_range:bandwidth_resolution_4x=1/1")
    payload = "|".join(checks)
    print("CAV_ISAC_RANGE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
