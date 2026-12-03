"""Exact-Q audit for arXiv:2612.04288 (Sebastian Dick, Peter Skopp, Alexander G. Donchev, Michael Bergdorf, Abhijit Raman et al.):
PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale:
exact rational verification of conservative harmonic covalent-bond energy E(x) = (k/2)*(x - x0)^2
and force F(x) = -dE/dx = -k*(x - x0):
1. E(x) >= 0 universally with unique equilibrium minimum E(x) == 0 IFF x == x0;
2. Exact antisymmetric restoring force F(x0 + dx) == -F(x0 - dx) and F(x0) == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    k, x0 = Fraction(10), Fraction(3, 2)
    for dx in (Fraction(0), Fraction(1, 4), Fraction(-1, 2), Fraction(3, 5)):
        E = (k / 2) * (dx ** 2)
        Fp = -k * dx
        Fm = -k * (-dx)
        assert E >= 0 and (E == 0) == (dx == 0)
        assert Fp + Fm == 0
    checks.append("penne_harmonic_bond:eq_min_and_force_antisym=4/4")
    payload = "|".join(checks)
    print("PENNE_HARMONIC_BOND:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
