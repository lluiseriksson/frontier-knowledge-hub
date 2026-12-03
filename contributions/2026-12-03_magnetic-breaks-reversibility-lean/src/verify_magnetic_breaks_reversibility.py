"""Exact-Q audit for arXiv:2612.02747 (Shahriar Aslani, Abdol-Reza Mansouri, Daniel Offin):
Eliminating reversible orbits via magnetic perturbation:
exact time-reversal invariance of classical H_0(q, p) = p^2/2 + V(q) vs exact
reversibility-breaking odd shift H_mag(q, -p) - H_mag(q, p) = 2*A*p != 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Classical Hamiltonian H0(p, V) = p^2/2 + V: strictly reversible H0(-p, V) == H0(p, V)
    p, V = Fraction(5, 2), Fraction(7, 3)
    h0_pos = p**2 / 2 + V
    h0_neg = (-p)**2 / 2 + V
    assert h0_pos == h0_neg
    # Magnetic Hamiltonian H_mag(p, A, V) = (p - A)^2/2 + V with A = 3/4 != 0:
    A = Fraction(3, 4)
    hm_pos = (p - A)**2 / 2 + V
    hm_neg = (-p - A)**2 / 2 + V
    diff = hm_neg - hm_pos
    assert diff == 2 * A * p == Fraction(15, 4) != 0
    checks.append(f"classical_rev=0,magnetic_break={diff}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MAGNETIC_BREAKS_REVERSIBILITY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
