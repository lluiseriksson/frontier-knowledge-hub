"""Exact-Q audit for arXiv:2612.03655 (Achraf El Messaoudi, Karim Cherifi, Yann Le Gorrec, Yongxin Wu):
Spectral bias in linear port-Hamiltonian (pH) system identification:
exact skew-symmetric power neutrality x^T J x = 0 and passive dissipation
dH/dt = x^T (J - R) x = -x^T R x <= 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2D Port-Hamiltonian matrix A = J - R with J = [[0, j], [-j, 0]], R = diag(r1, r2) >= 0
    j = Fraction(7, 3)
    r1, r2 = Fraction(2, 5), Fraction(3, 4)
    x1, x2 = Fraction(5, 2), Fraction(-4, 3)
    # Skew power x^T J x == 0 identically
    skew_power = x1 * (j * x2) + x2 * (-j * x1)
    assert skew_power == 0
    # Total power x^T (J - R) x == -(r1*x1^2 + r2*x2^2) <= 0
    diss_power = x1 * (j * x2 - r1 * x1) + x2 * (-j * x1 - r2 * x2)
    assert diss_power == -(r1 * x1**2 + r2 * x2**2) == Fraction(-23, 6) < 0
    checks.append(f"ph_skew_power={skew_power},diss_power={diss_power}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PORT_HAMILTONIAN_SPECTRAL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
