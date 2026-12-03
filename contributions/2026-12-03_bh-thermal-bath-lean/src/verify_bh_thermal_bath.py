"""Exact-Q audit for arXiv:2612.03606 (Dimitrios Kranas, Emmanouil Bougioukoglou, Vincent Vennin):
Black Holes in Thermal Environments: From Primordial to Supermassive:
exact rational verification of the Hawking-vs-thermal-bath critical mass bifurcation:
Hawking temperature T_H = 1 / (8 * pi * M) vs bath temperature T_b yields net mass rate
dM/dt proportional to M^2 * (T_b^4 - T_H^4):
- M > M_crit (T_H < T_b): accretion dominates -> dM/dt > 0 (black hole GROWS!),
- M < M_crit (T_H > T_b): Hawking emission dominates -> dM/dt < 0 (black hole EVAPORATES!),
- M = M_crit (T_H = T_b): unstable thermal equilibrium (dM/dt = 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Stefan-Boltzmann net mass rate sign (T_b^4 - T_H^4) with T_H(M) = C / M:
    # Critical mass M_crit = C / T_b:
    C, T_b = Fraction(1), Fraction(1, 2)
    M_crit = C / T_b  # M_crit = 2
    assert M_crit == Fraction(2)
    for M in (Fraction(1, 2), Fraction(1), Fraction(3, 2)):  # M < M_crit -> evaporate!
        T_H = C / M
        assert T_b**4 - T_H**4 < 0
    assert T_b**4 - (C / M_crit)**4 == 0  # exact equilibrium!
    for M in (Fraction(5, 2), Fraction(3), Fraction(10)):  # M > M_crit -> grow!
        T_H = C / M
        assert T_b**4 - T_H**4 > 0
    checks.append("bh_thermal_bath:evap_lt=3/3,eq_zero=True,grow_gt=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BH_THERMAL_BATH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
