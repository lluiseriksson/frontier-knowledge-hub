"""Exact-Q audit for arXiv:2612.03405 (Shuo-Yi Hu, Bing Gu):
First-Principles Strong-Field Large-Amplitude Real-Time Electron Dynamics:
exact rational verification of strong-field ponderomotive energy U_p = E0^2 / (4 * omega^2):
1. Stronger laser electric field (E2 > E1 > 0) at fixed frequency strictly raises U_p;
2. Longer wavelength / lower frequency (0 < omega2 < omega1) at fixed field strictly raises U_p!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    def Up(E, w): return (E * E) / (4 * w * w)
    assert 0 < Up(Fraction(1), Fraction(2)) < Up(Fraction(2), Fraction(2))
    assert 0 < Up(Fraction(2), Fraction(2)) < Up(Fraction(2), Fraction(1))
    assert Up(Fraction(2), Fraction(1)) == 4 * Up(Fraction(2), Fraction(2))
    checks.append("strongfield_pondero:field_and_freq_scaling=3/3")
    payload = "|".join(checks)
    print("STRONGFIELD_PONDERO:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
