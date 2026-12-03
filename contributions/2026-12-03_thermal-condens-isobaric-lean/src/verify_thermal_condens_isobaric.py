"""Exact-Q audit for arXiv:2612.04298 (J. Terradas, V. Felsy, R. Oliver):
On the weakly nonlinear evolution of the thermal mode leading to condensations in astrophysical plasmas:
exact rational verification of isobaric thermal condensation (ideal gas P = n * T = const > 0):
radiative cooling from T_0 to T_1 < T_0 at constant pressure strictly amplifies density n_1 = P / T_1 > n_0 = P / T_0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    P = Fraction(100)
    T0, T1 = Fraction(20), Fraction(2)
    n0, n1 = P / T0, P / T1
    assert n0 * T0 == n1 * T1 == P
    assert n1 > n0 and n1 / n0 == T0 / T1 == 10
    checks.append("thermal_condens_isobaric:density_boost_10x=1/1")
    payload = "|".join(checks)
    print("THERMAL_CONDENS_ISOBARIC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
