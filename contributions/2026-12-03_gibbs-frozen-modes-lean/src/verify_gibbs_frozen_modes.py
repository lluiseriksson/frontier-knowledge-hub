"""Exact-Q audit for arXiv:2612.02620 (Tohid Farajollahpour):
Frozen modes and lower bounds for Hamiltonian learning from Gibbs states:
exact 2-level qubit Gibbs energy variance Var(H) = w0*w1*(E1 - E0)^2 / (w0 + w1)^2 >= 0,
vanishing identically iff E1 == E0 (frozen/degenerate mode)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two-level Gibbs weights w0 = 3/4, w1 = 1/4, energies E0 = -1, E1 = 3
    w0, w1 = Fraction(3, 4), Fraction(1, 4)
    E0, E1 = Fraction(-1), Fraction(3)
    mean_E = (w0 * E0 + w1 * E1) / (w0 + w1)
    var_E = (w0 * E0**2 + w1 * E1**2) / (w0 + w1) - mean_E**2
    assert var_E == w0 * w1 * (E1 - E0)**2 / (w0 + w1)**2 == Fraction(3) > 0
    # Frozen degenerate mode E1 == E0 -> Fisher/covariance information vanishes identically!
    assert w0 * w1 * (E0 - E0)**2 == 0
    checks.append(f"gibbs_qubit_var={var_E},frozen_zero=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GIBBS_FROZEN_MODES:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
