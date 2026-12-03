"""Exact-Q audit for arXiv:2612.03225 (Li Jinhai, Wang Jiejun, Liu Teng, Zhang Guoshu):
Magnetohydrodynamic Investigations of the Magnetic Mirror Dipole:
exact rational verification of adiabatic magnetic-mirror loss-cone confinement:
for mirror ratio R_m = B_max / B_min > 1, the loss-cone sine-squared boundary is sin^2(theta_c) = 1 / R_m,
so increasing mirror ratio R_m2 > R_m1 > 1 STRICTLY shrinks the loss cone (0 < 1/R_m2 < 1/R_m1 < 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Bmin = Fraction(1)
    for Bmax1, Bmax2 in ((Fraction(2), Fraction(5)), (Fraction(4), Fraction(10))):
        lc1, lc2 = Bmin / Bmax1, Bmin / Bmax2
        assert 0 < lc2 < lc1 < 1
    checks.append("mirror_dipole_losscone:shrinking_cone=2/2")
    payload = "|".join(checks)
    print("MIRROR_DIPOLE_LOSSCONE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
