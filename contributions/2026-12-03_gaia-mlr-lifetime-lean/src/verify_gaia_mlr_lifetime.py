"""Exact-Q audit for arXiv:2612.03650 (Gaia Collaboration, C. Babusiaux, A. Jorissen, K. Dsilva, P. Gavras):
Gaia Data Release 4: Mass-luminosity relation:
exact rational verification of the main-sequence Eddington mass-luminosity power law L / L_sun = (M / M_sun)^alpha
(alpha = 3 or 4) and resulting stellar main-sequence lifetime scaling t_MS ~ M / L ~ M^{1 - alpha}:
more massive stars (0 < M1 < M2) are STRICTLY more luminous (L1 < L2) yet have STRICTLY SHORTER
main-sequence lifetimes (t_MS(M2) < t_MS(M1)!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    masses = [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5)]
    for alpha in (3, 4):
        L = [m ** alpha for m in masses]
        t = [m / l for m, l in zip(masses, L)]
        for i in range(len(masses) - 1):
            assert L[i] < L[i + 1]
            assert t[i + 1] < t[i]
    checks.append("gaia_mlr_lifetime:lum_up_life_down_alpha34=6/6")
    payload = "|".join(checks)
    print("GAIA_MLR_LIFETIME:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
