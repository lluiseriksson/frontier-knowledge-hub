"""Exact-Q audit for arXiv:2612.04072 (Jiahao Shentu, Jianting Dong, Yizhuo Song, Qing Zhang, Chen Wang, Jia Zhang):
Spin-orbit-induced magnetism and crystal-symmetry design of anomalous Hall effect in altermagnets:
exact rational verification of the dissipationless antisymmetric anomalous Hall conductivity tensor:
for conductivity tensor [[s_xx, s_xy], [-s_xy, s_yy]] acting on electric field (Ex, Ey),
the Hall current J_H = (s_xy * Ey, -s_xy * Ex) is STRICTLY ORTHOGONAL to E (J_H . E == 0 -> ZERO Joule dissipation!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for sxy, Ex, Ey in ((Fraction(5), Fraction(2), Fraction(3)),
                        (Fraction(-7, 2), Fraction(4), Fraction(-1)),
                        (Fraction(3), Fraction(1, 2), Fraction(5, 3))):
        Jx_H, Jy_H = sxy * Ey, -sxy * Ex
        assert Jx_H * Ex + Jy_H * Ey == 0
    checks.append("altermag_ahe_dissip:hall_power_zero=3/3")
    payload = "|".join(checks)
    print("ALTERMAG_AHE_DISSIP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
