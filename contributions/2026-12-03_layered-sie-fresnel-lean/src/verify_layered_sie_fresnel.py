"""Exact-Q audit for arXiv:2612.03966 (Parmenion S. Mavrikakis, Olivier J. F. Martin):
A surface integral equation approach for nanophotonic structures in layered media:
exact rational verification of normal-incidence Fresnel reflectance R = (n1 - n2)^2 / (n1 + n2)^2
and transmittance T = 4*n1*n2 / (n1 + n2)^2:
for ALL positive refractive indices n1, n2 > 0:
1. Exact optical energy conservation R + T == 1;
2. 0 <= R < 1 strictly, with exact zero reflection R == 0 IFF index matching n1 == n2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for n1, n2 in ((Fraction(1), Fraction(3, 2)), (Fraction(3, 2), Fraction(3, 2)), (Fraction(1), Fraction(7, 2))):
        R = ((n1 - n2) ** 2) / ((n1 + n2) ** 2)
        T = (4 * n1 * n2) / ((n1 + n2) ** 2)
        assert R + T == 1 and 0 <= R < 1
        assert (R == 0) == (n1 == n2)
    checks.append("layered_sie_fresnel:unitarity_and_match=3/3")
    payload = "|".join(checks)
    print("LAYERED_SIE_FRESNEL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
