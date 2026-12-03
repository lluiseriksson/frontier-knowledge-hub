"""Exact-Q audit for arXiv:2612.01967 (Lucciano A. Letelier, Simas Melnikas, Julijanija Nikitina,
Shih-Hui Gilbert Chang, Chia-Yuan Chang et al.):
Bragg-like periodically structured gratings for angular filtering in diffraction:
exact rational verification of 2D reciprocal-lattice Bragg-Littrow back-diffraction resonance:
for incident transverse momentum k_x and grating reciprocal vector G_x, m-th order diffraction
k'_x = k_x - m*G_x satisfies exact specular back-diffraction k'_x == -k_x (Littrow condition!)
IF AND ONLY IF 2*k_x == m*G_x, preserving exact kinetic wavevector norm k'_x^2 == k_x^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Bragg-Littrow resonance 2*k_x == m*G_x => k'_x = k_x - m*G_x == -k_x and k'_x^2 == k_x^2:
    for m in (1, 2, 3):
        for gx in (Fraction(2), Fraction(3, 2), Fraction(5)):
            kx_lit = (m * gx) / 2
            kxp = kx_lit - m * gx
            assert kxp == -kx_lit and kxp * kxp == kx_lit * kx_lit
            # Detuned incidence kx != kx_lit breaks norm equality k'_x^2 != k_x^2 (angular filter!):
            kx_det = kx_lit + Fraction(1, 4)
            kxp_det = kx_det - m * gx
            assert kxp_det * kxp_det != kx_det * kx_det
    checks.append("bragg_littrow_filt:littrow_exact=9/9,detune_reject=9/9")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BRAGG_LITTROW_FILT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
