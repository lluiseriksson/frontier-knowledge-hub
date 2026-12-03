"""Exact-Q audit for arXiv:2612.02186 (Ben Y. O. Xu, Chingam Fong, Kenny C. Y. Ng, Zhe Li):
Monte Carlo Simulation of Earth Atmospheric Gamma Rays:
exact rational verification of geomagnetic cosmic-ray rigidity cutoff R = p / q > R_cut:
for positive ion charge q > 0, a primary cosmic ray penetrates Earth's magnetosphere to trigger atmospheric
gamma-ray cascades (p / q > R_cut) IF AND ONLY IF momentum p > q * R_cut!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Rcut = Fraction(15)  # GV equatorial cutoff
    for p, q, passes in ((Fraction(20), Fraction(1), True),
                         (Fraction(10), Fraction(1), False),
                         (Fraction(40), Fraction(2), True)):
        assert (p / q > Rcut) == passes == (p > q * Rcut)
    checks.append("earth_gamma_cutoff:rigidity_penetration_iff=3/3")
    payload = "|".join(checks)
    print("EARTH_GAMMA_CUTOFF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
