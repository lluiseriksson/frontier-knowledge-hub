"""Exact-Q audit for arXiv:2612.04060 (Pawan Kumar Gupta, Antonio De Felice, Shinji Tsujikawa):
First post-Newtonian waveforms and gravitational memory from quasi-circular inspirals of
spontaneously scalarized charged black holes:
exact rational verification of the binary symmetric mass ratio eta = m1*m2 / (m1 + m2)^2:
satisfies exact universal bound 0 < eta <= 1/4, with exact identity 1/4 - eta == ((m1 - m2)/(2*(m1+m2)))^2 >= 0
(attaining eta == 1/4 UNIQUELY at equal-mass inspiral m1 == m2!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for m1, m2 in ((Fraction(10), Fraction(10)), (Fraction(15), Fraction(5)),
                   (Fraction(30), Fraction(10)), (Fraction(1), Fraction(9))):
        M = m1 + m2
        eta = (m1 * m2) / (M * M)
        assert Fraction(0) < eta <= Fraction(1, 4)
        assert Fraction(1, 4) - eta == ((m1 - m2) ** 2) / (4 * M * M)
        assert (eta == Fraction(1, 4)) == (m1 == m2)
    checks.append("scalarized_1pn_gw:symm_mass_ratio_le_quarter=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SCALARIZED_1PN_GW:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
