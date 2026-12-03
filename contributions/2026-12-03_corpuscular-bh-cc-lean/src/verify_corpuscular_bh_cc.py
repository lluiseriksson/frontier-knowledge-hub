"""Exact-Q audit for arXiv:2612.02287 (Eliseo Pavone):
A corpuscular description of cosmologically coupled black holes:
exact rational verification of the Dvali-Gomez quantum N-portrait mass-wavelength scaling:
a black hole of gravitational radius R ~ L consists of N = (R / L_P)^2 soft gravitons of
wavelength R and energy hbar/R each, giving total mass M = N * (hbar / R) ~ R / L_P^2;
therefore stretching the constituent wavelength R -> a * R (a > 1) increases total mass M -> a * M
(cosmological coupling k = 1 in M(a) = M_0 * (a / a_0)^k)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Dvali-Gomez N-portrait relations (in Planck units L_P = hbar = 1):
    # N(R) = R^2 gravitons, each with energy E_g(R) = 1 / R => total BH mass M(R) = N(R) * E_g(R) == R!
    # Stretching R -> a * R (cosmic expansion factor a > 1): N -> a^2 * N, E_g -> E_g / a, M -> a * M > M!
    for R in (Fraction(2), Fraction(5), Fraction(10)):
        for a in (Fraction(3, 2), Fraction(2), Fraction(4)):
            N0 = R * R
            Eg0 = Fraction(1) / R
            M0 = N0 * Eg0
            R1 = a * R
            N1 = R1 * R1
            Eg1 = Fraction(1) / R1
            M1 = N1 * Eg1
            assert M0 == R and M1 == a * M0 > M0
            assert N1 == a * a * N0
    checks.append("corpuscular_bh_cc:n_portrait_linear_growth=9/9")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CORPUSCULAR_BH_CC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
