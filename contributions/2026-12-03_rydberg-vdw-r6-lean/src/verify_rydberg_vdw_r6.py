"""Exact-Q audit for arXiv:2612.01486 (Keshav Venkataraman, Siddharth Seetharaman, Rejish Nath):
Engineering genuine multipartite entanglement in Rydberg atom arrays using a mobile atom:
exact rational verification of Rydberg van der Waals blockade interaction V(R) = C6 / R^6:
bringing a mobile atom closer (0 < R1 < R2) strictly strengthens blockade interaction C6/R1^6 > C6/R2^6,
and halving separation (R2 = 2 * R1) amplifies blockade energy by EXACT factor 64 = 2^6!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C6 = Fraction(1000000)
    for R1 in (1, 2, 3, 5):
        R2 = 2 * R1
        v1 = C6 / (R1 ** 6)
        v2 = C6 / (R2 ** 6)
        assert v1 == 64 * v2 and v2 < v1
    checks.append("rydberg_vdw_r6:exact_64x_halving=4/4")
    payload = "|".join(checks)
    print("RYDBERG_VDW_R6:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
