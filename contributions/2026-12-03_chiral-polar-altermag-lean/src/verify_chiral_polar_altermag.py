"""Exact-Q audit for arXiv:2612.01564 (Palanichamy Gayathri, Biplab Sanyal, Jonas Fransson):
Chiral polar d-wave altermagnets with magnetochiral spin splitting in two-dimensional hybrid metal halides:
exact rational verification of combined polar-chiral + d-wave altermagnet dispersion
Delta(kx, ky) = lam * kx + tJ * (kx^2 - ky^2):
1. Exact even/odd decomposition: (Delta(k) + Delta(-k))/2 == tJ*(kx^2 - ky^2) (pure d-wave altermagnet!),
   (Delta(k) - Delta(-k))/2 == lam*kx (pure magnetochiral linear splitting!);
2. Whenever lam != 0 and kx != 0, inversion symmetry is STRICTLY broken: Delta(-k) != Delta(k)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lam, tJ = Fraction(2), Fraction(3)
    def d(kx, ky): return lam * kx + tJ * (kx * kx - ky * ky)
    for kx, ky in ((Fraction(1), Fraction(2)), (Fraction(3), Fraction(-1)), (Fraction(-2), Fraction(2))):
        even = (d(kx, ky) + d(-kx, -ky)) / 2
        odd = (d(kx, ky) - d(-kx, -ky)) / 2
        assert even == tJ * (kx * kx - ky * ky)
        assert odd == lam * kx
        assert d(-kx, -ky) != d(kx, ky)
    checks.append("chiral_polar_altermag:even_odd_decomp=3/3,inv_broken=3/3")
    payload = "|".join(checks)
    print("CHIRAL_POLAR_ALTERMAG:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
