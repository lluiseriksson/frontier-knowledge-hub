"""Exact-Q audit for arXiv:2612.03297 (Zachary Knowlan, Jacob S. Merson):
An Exponentially Stiffening Micromorphic Material Model for Fibrous Materials:
exact rational verification of Green-Lagrange finite strain E_GL = (lam^2 - 1) / 2 (stretch lam > 0):
tension (lam > 1) <-> E_GL > 0, undeformed (lam == 1) <-> E_GL == 0, compression (0 < lam < 1) <-> E_GL < 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for lam in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)):
        EGL = (lam * lam - 1) / 2
        assert (EGL > 0) == (lam > 1)
        assert (EGL == 0) == (lam == 1)
        assert (EGL < 0) == (lam < 1)
    checks.append("fibrous_green_lagrange:stretch_trichotomy=4/4")
    payload = "|".join(checks)
    print("FIBROUS_GREEN_LAGRANGE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
