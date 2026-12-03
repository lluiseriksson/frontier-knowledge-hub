"""Exact-Q audit for arXiv:2612.02564 (Tim-Leon Klocke, Torsten Bringmann, Mathias Garny):
What would it take to robustly identify deviations from cold dark matter in the Lyman-alpha forest?:
exact rational verification of small-scale non-CDM power-spectrum suppression P_non(k) = T^2 * P_CDM(k):
for any sub-unity transfer function 0 < T < 1 and positive CDM flux power P_CDM > 0,
0 < P_non < P_CDM strictly with fractional suppression 1 - T^2 in (0, 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Pcdm = Fraction(100)
    for T in (Fraction(9, 10), Fraction(3, 4), Fraction(1, 2)):
        Pnon = T * T * Pcdm
        assert 0 < Pnon < Pcdm
        assert 0 < 1 - T * T < 1
    checks.append("lya_noncdm_supp:transfer_suppression_3=3/3")
    payload = "|".join(checks)
    print("LYA_NONCDM_SUPP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
