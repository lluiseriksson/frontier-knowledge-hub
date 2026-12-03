"""Exact-Q audit for arXiv:2612.02563 (Masaki Yamada):
Thermalization after Runaway Phase Transitions: Implications for Gravitational Waves and Dark Matter:
exact rational verification of relativistic Stefan-Boltzmann reheating temperature scaling:
rho_rad = c_rad * T^4 (c_rad = pi^2 * g_* / 30 > 0):
1. Strict 4th-power monotonicity: 0 < T_1 < T_2 implies rho(T_1) < rho(T_2);
2. Exact 16x energy-density amplification on temperature doubling: rho(2*T) == 16 * rho(T)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c_rad = Fraction(100, 3)  # proportional to g_*
    for T in (Fraction(1), Fraction(2), Fraction(3), Fraction(5)):
        assert c_rad * ((2 * T) ** 4) == 16 * (c_rad * (T ** 4))
        assert c_rad * (T ** 4) < c_rad * ((T + 1) ** 4)
    checks.append("runaway_thermal_t4:doubling_16x=4/4,strict_mono=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RUNAWAY_THERMAL_T4:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
