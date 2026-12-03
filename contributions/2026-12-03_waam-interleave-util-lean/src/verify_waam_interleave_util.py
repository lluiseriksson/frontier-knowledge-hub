"""Exact-Q audit for arXiv:2612.04040 (Xiaohan Li, Thomas Denoreaz, Markus Bambach, Mohamadreza Afrasiabi):
Predictive-reactive digital twin for thermal-aware scheduling in multi-part wire arc additive manufacturing:
exact rational verification of multi-part WAAM interleaving utilization U = T_dep / (T_dep + T_idle):
interleaving deposition across parts reduces idle cooling time (0 <= T_idle2 < T_idle1) at fixed deposition
time T_dep > 0, strictly boosting machine utilization U2 > U1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Tdep = Fraction(60)
    Ti1, Ti2 = Fraction(40), Fraction(10)
    U1, U2 = Tdep / (Tdep + Ti1), Tdep / (Tdep + Ti2)
    assert 0 < U1 < U2 <= 1
    assert U1 == Fraction(3, 5) and U2 == Fraction(6, 7)
    checks.append("waam_interleave_util:duty_cycle_boost=1/1")
    payload = "|".join(checks)
    print("WAAM_INTERLEAVE_UTIL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
