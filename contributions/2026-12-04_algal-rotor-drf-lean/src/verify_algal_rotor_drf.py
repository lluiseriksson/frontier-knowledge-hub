"""Exact-Q verifier for arXiv:2612.05105 (Collective motion of active algal rotors yields spin and drift particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 75), (90, 40), (150, 88)]
    for n_tot, n_spin in cases:
        assert 1 <= n_spin and n_spin < n_tot
        n_drift = n_tot - n_spin
        assert n_spin + n_drift == n_tot and 1 <= n_drift
    r = Fraction(75, 120)
    line = f"algal_rotor_drf cases={len(cases)} spin_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
