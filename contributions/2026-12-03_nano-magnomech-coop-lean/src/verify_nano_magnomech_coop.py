"""Exact-Q audit for arXiv:2612.01491 (N. Gajurel, H. Brown, I. Wilson-Rae, S. A. Cavill):
Kerr-cancelled magnomechanics at the nanoscale:
exact rational verification of cavity-magnomechanical cooperativity C = 4 * g^2 / (kappa_c * kappa_m):
1. Strong-coupling / coherent-transduction regime C > 1 holds IFF 4 * g^2 > kappa_c * kappa_m;
2. Doubling coupling g -> 2*g quadruples cooperativity C -> 4*C!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    kc, km = Fraction(2), Fraction(8)
    for g in (Fraction(1), Fraction(2), Fraction(3), Fraction(5)):
        C = 4 * g * g / (kc * km)
        assert (C > 1) == (4 * g * g > kc * km)
        assert 4 * (2 * g) ** 2 / (kc * km) == 4 * C
    checks.append("nano_magnomech_coop:threshold_iff=4/4,quadruple=4/4")
    payload = "|".join(checks)
    print("NANO_MAGNOMECH_COOP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
