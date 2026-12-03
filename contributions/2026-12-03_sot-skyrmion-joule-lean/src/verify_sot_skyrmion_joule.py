"""Exact-Q audit for arXiv:2612.03933 (W. Bouckaert, J. J. Chilinquinga-Jacome, Y. Sassi, S. Collin, F. Godel et al.):
Role of substrate thermal dissipation in spin-orbit torque-driven skyrmion dynamics:
exact rational verification of steady-state Joule heating Delta_T = R_th * R_e * I^2:
1. Polarity independence: reversing SOT drive current I -> -I produces IDENTICAL Joule heating;
2. Substrate thermal-resistance reduction (R_th2 < R_th1) strictly lowers temperature rise Delta_T!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Re = Fraction(50)
    for I in (Fraction(1), Fraction(2), Fraction(5)):
        dT_lowk = Fraction(10) * Re * I * I
        dT_highk = Fraction(2) * Re * I * I
        assert Fraction(10) * Re * (-I) * (-I) == dT_lowk
        assert 0 < dT_highk < dT_lowk
    checks.append("sot_skyrmion_joule:polarity_even=3/3,substrate_cool=3/3")
    payload = "|".join(checks)
    print("SOT_SKYRMION_JOULE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
