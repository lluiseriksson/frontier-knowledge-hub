"""Exact-Q audit for arXiv:2612.01464 (Chongqing Li, Yibin Fu, Yang Liu):
Tuning elastic waves in pre-stressed compressible periodic metastructures:
exact rational verification of bilayer periodic metastructure unit-cell volume fractions:
for layer thicknesses L_A > 0 and L_B > 0 with period L = L_A + L_B, volume fractions
f_A = L_A / L and f_B = L_B / L satisfy 0 < f_A < 1, 0 < f_B < 1, and f_A + f_B == 1 identically!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for LA, LB in ((3, 7), (5, 5), (2, 13)):
        L = LA + LB
        fA, fB = Fraction(LA, L), Fraction(LB, L)
        assert 0 < fA < 1 and 0 < fB < 1 and fA + fB == 1
    checks.append("elastic_meta_cell:bilayer_period_comp=3/3")
    payload = "|".join(checks)
    print("ELASTIC_META_CELL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
