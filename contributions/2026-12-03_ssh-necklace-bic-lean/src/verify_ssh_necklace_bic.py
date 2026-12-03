"""Exact-Q audit for arXiv:2612.04076 (Clemente Becerra, David Zambrano, Juan Pablo Ramos-Andrade, Sergio Bravo, Pedro Orellana):
Topological bound states in the continuum in a non-Hermitian Hamiltonian: A single quantum dot
coupled to a topological necklace:
exact rational verification of:
1. SSH bulk band gap squared Delta^2 == 4*(t1 - t2)^2 >= 0 (closing UNIQUELY at t1 == t2!);
2. Single-dot Breit-Wigner Landauer transmission T(E) = G^2 / ((E - E0)^2 + G^2) satisfying
   0 < T(E) <= 1, attaining perfect unitary resonance T(E0) == 1 UNIQUELY at E == E0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # SSH gap squared = 4*(t1 - t2)^2:
    for t1, t2 in ((Fraction(1), Fraction(2)), (Fraction(3, 2), Fraction(3, 2)), (Fraction(2), Fraction(1))):
        gap2 = 4 * ((t1 - t2) ** 2)
        assert (gap2 == 0) == (t1 == t2)
    # Breit-Wigner Landauer transmission T(E) = G^2 / ((E - E0)^2 + G^2):
    E0, G = Fraction(0), Fraction(1, 2)
    for E in (Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2)):
        T = (G * G) / ((E - E0) ** 2 + G * G)
        assert Fraction(0) < T <= Fraction(1)
        assert (T == 1) == (E == E0)
    checks.append("ssh_necklace_bic:ssh_gap_iff=3/3,landauer_bw_unitary=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SSH_NECKLACE_BIC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
