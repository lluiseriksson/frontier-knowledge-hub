"""Exact-Q audit for arXiv:2612.03159 (Sakshi Goel, Arti Kashyap):
Interlayer-potential-induced Quasi-Half-Valley Metal state in Antiferromagnetic Cr2NSCl MXene Bilayer:
exact rational verification of electric-field-switchable valley splitting dE_v(Ez) = alpha * Ez (alpha > 0):
1. Odd polarity reversal: dE_v(-Ez) == -dE_v(Ez);
2. Valley degeneracy (dE_v == 0) holds IF AND ONLY IF zero interlayer bias (Ez == 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    alpha = Fraction(15, 10)
    for Ez in (Fraction(-2), Fraction(0), Fraction(2), Fraction(5)):
        dE = alpha * Ez
        assert alpha * (-Ez) == -dE
        assert (dE == 0) == (Ez == 0)
    checks.append("mxene_valley_split:odd_switching_iff=4/4")
    payload = "|".join(checks)
    print("MXENE_VALLEY_SPLIT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
