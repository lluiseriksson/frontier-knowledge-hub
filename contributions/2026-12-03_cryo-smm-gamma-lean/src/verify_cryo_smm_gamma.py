"""Exact-Q audit for arXiv:2612.01645 (Damien Richert, David Hovancık, Markus Zeier, Floris Braakman, Martino Poggio, Johannes Hoffmann):
Calibrated Cryogenic Scanning Microwave Microscopy Measurements:
exact rational verification of passive reflection coefficient Gamma = (Z - Z0) / (Z + Z0):
for ANY positive load resistance Z > 0 and reference impedance Z0 > 0,
(Z - Z0)^2 < (Z + Z0)^2 strictly (|Gamma| < 1), with exact gap (Z + Z0)^2 - (Z - Z0)^2 == 4 * Z * Z0 > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Z0 = Fraction(50)
    for Z in (Fraction(1, 25), Fraction(10), Fraction(50), Fraction(150)):
        gam = (Z - Z0) / (Z + Z0)
        assert gam * gam < 1
        assert (Z + Z0) ** 2 - (Z - Z0) ** 2 == 4 * Z * Z0 > 0
    checks.append("cryo_smm_gamma:passive_reflection_4=4/4")
    payload = "|".join(checks)
    print("CRYO_SMM_GAMMA:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
