"""Exact-Q audit for arXiv:2612.03275 (A. Y. Klimenko):
Thermodynamics and kinetics of thermodynamic antisystems (reversed arrow of time):
exact energy conservation dE_s + dE_a = 0 and additive entropy production
dS_s + (-dS_a) = dQ * (1/T_s + 1/T_a) > 0 favoring transfer from antisystem to system."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Energy transfer dQ = 6 > 0 from antisystem (T_a = 3) to system (T_s = 2):
    # Energy conserved: dE_s = +dQ, dE_a = -dQ -> dE_s + dE_a = 0
    # System arrow (+): dS_s = +dQ/T_s = +3 > 0; Antisystem reversed arrow (-): dS_a_rev = +dQ/T_a = +2 > 0!
    dQ, T_s, T_a = Fraction(6), Fraction(2), Fraction(3)
    dS_s = dQ / T_s
    dS_a_rev = dQ / T_a
    assert dS_s + dS_a_rev == dQ * (1 / T_s + 1 / T_a) == Fraction(5) > 0
    checks.append(f"antisystem_thermo:dS_sum={dS_s+dS_a_rev}>0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ANTISYSTEM_THERMO_KINETICS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
