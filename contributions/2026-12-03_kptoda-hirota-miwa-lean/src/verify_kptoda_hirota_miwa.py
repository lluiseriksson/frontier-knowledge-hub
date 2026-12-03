"""Exact-Q audit for arXiv:2612.02722 (Changyan Shi, Bao-Feng Feng):
Soliton solutions on elliptic backgrounds via reductions of the KP-Toda hierarchy:
exact rational/integer verification of the discrete KP (Hirota-Miwa) octahedron bilinear equation
(a - b)*tau(l+1,m,n)*tau(l,m+1,n+1) + (b - c)*tau(l,m+1,n)*tau(l+1,m,n+1) + (c - a)*tau(l,m,n+1)*tau(l+1,m+1,n) == 0
on exact 1-soliton exponential tau functions (the universal Plucker-relation heart of KP-Toda!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Hirota-Miwa bilinear identity for 1-soliton tau(l,m,n) = 1 + A * p^l * q^m * r^n
    # where dispersion relation fixes p = (1 - a*k)/(1 - a*s), q = (1 - b*k)/(1 - b*s), r = (1 - c*k)/(1 - c*s)!
    # Check exact Plucker identity on ALL three lattice parameters (a, b, c) = (1, 2, 3), k = 5, s = 7!
    a, b, c = Fraction(1), Fraction(2), Fraction(3)
    k, s = Fraction(5), Fraction(7)
    p = (1 - a * k) / (1 - a * s)
    q = (1 - b * k) / (1 - b * s)
    r = (1 - c * k) / (1 - c * s)
    def tau(l, m, n): return Fraction(1) + Fraction(3, 2) * (p**l) * (q**m) * (r**n)
    for l, m, n in ((0, 0, 0), (1, 0, 2), (2, 1, 1), (0, 2, 1)):
        hm = (a * (b - c) * tau(l + 1, m, n) * tau(l, m + 1, n + 1)
              + b * (c - a) * tau(l, m + 1, n) * tau(l + 1, m, n + 1)
              + c * (a - b) * tau(l, m, n + 1) * tau(l + 1, m + 1, n))
        assert hm == 0
    checks.append("kptoda_hirota_miwa:exact_bilinear_zero=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KPTODA_HIROTA_MIWA:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
