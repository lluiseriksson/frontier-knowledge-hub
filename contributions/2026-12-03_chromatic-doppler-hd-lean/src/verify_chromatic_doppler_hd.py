"""Exact-Q audit for arXiv:2612.02146 (Mariana A. F. de Melo e Sousa, E. Cristo, H. M. Cegla, O. Demangeon):
Chromatic Doppler tomography: Exploring HD 209458 b and HD 189733 b:
exact rational verification of chromatic transmission-spectroscopy transit depth delta(lam) = (R_p(lam) / R_*)^2:
an absorbing spectral band increases effective planetary radius R_p(lam1) = R_0 + H > R_0, strictly
increasing chromatic transit depth delta(lam1) > delta_0 with exact annulus excess (2*R_0*H + H^2)/R_*^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    R0, H, Rs = Fraction(10), Fraction(1), Fraction(100)
    d0 = (R0 / Rs) ** 2
    d1 = ((R0 + H) / Rs) ** 2
    assert d1 - d0 == (2 * R0 * H + H * H) / (Rs * Rs) > 0
    checks.append("chromatic_doppler_hd:annulus_depth_excess=1/1")
    payload = "|".join(checks)
    print("CHROMATIC_DOPPLER_HD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
