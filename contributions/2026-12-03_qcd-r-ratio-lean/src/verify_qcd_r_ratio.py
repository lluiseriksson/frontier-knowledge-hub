"""Exact-Q audit for arXiv:2612.03725 (Xiang-Kun Dong, Qi-Ming Li, Ulf-G. Meißner, Chang-Zheng Yuan):
The hadronic R ratio and the timelike vacuum polarization factor in e+e- annihilation:
exact rational verification of leading-order QCD Born hadronic R-ratio R = N_c * sum(Q_f^2) (N_c = 3):
below charm threshold {u(+2/3), d(-1/3), s(-1/3)}: R_uds == 3*(4/9 + 1/9 + 1/9) == 2 exactly;
above open-charm threshold {u, d, s, c(+2/3)}: R_udsc == 2 + 3*(4/9) == 10/3 > 2, exact step +4/3!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Nc = 3
    q_u, q_d, q_s, q_c = Fraction(2, 3), Fraction(-1, 3), Fraction(-1, 3), Fraction(2, 3)
    R_uds = Nc * (q_u**2 + q_d**2 + q_s**2)
    R_udsc = R_uds + Nc * (q_c**2)
    assert R_uds == Fraction(2, 1)
    assert R_udsc == Fraction(10, 3)
    assert R_udsc - R_uds == Fraction(4, 3) > 0
    checks.append("qcd_r_ratio:uds_2_to_udsc_10over3=3/3")
    payload = "|".join(checks)
    print("QCD_R_RATIO:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
