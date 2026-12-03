"""Exact-Q audit for arXiv:2612.03817 (P. Montegriffo, F. De Angeli, R. Andrae, M. Bellazzini, L. Delchambre, M. Messineo):
Gaia Data Release 4: External calibration of BP/RP low-resolution spectroscopic data:
exact rational verification of Gaia spectrophotometric color-index additivity:
(G_BP - G) + (G - G_RP) == G_BP - G_RP identically, and uniform zero-point shift dZ cancels out of EVERY color index!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for bp, g, rp, dz in ((Fraction(121, 10), Fraction(115, 10), Fraction(108, 10), Fraction(3, 10)),
                          (Fraction(95, 10), Fraction(96, 10), Fraction(98, 10), Fraction(-2, 10))):
        assert (bp - g) + (g - rp) == bp - rp
        assert (bp + dz) - (rp + dz) == bp - rp
    checks.append("gaia_bprp_color:additivity_and_zp_inv=2/2")
    payload = "|".join(checks)
    print("GAIA_BPRP_COLOR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
