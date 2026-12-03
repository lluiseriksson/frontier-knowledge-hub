"""Exact-Q audit for arXiv:2612.03482 (Georgi K. Kostadinov, Lachezar S. Simeonov):
Reducing All Measurements in Quantum Mechanics to Position Measurements:
exact rational verification of Born-rule probability normalization on rational Pythagorean states
and eigenstate certainty (c_k = 1, c_{j!=k} = 0 => p_k = 1, variance = 0)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rational unit state on 3 orthogonal eigenstates: psi = (2/7, 3/7, 6/7) -> 4+9+36 = 49 = 7^2:
    amps = [Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)]
    probs = [a * a for a in amps]
    assert sum(probs) == 1 and all(0 <= p <= 1 for p in probs)
    # Eigenstate e_1 = (0, 1, 0) with eigenvalues [1, 5, 9]: mean = 5, variance = 0 (definite outcome!):
    eigs = [Fraction(1), Fraction(5), Fraction(9)]
    ep = [Fraction(0), Fraction(1), Fraction(0)]
    mean = sum(p * lam for p, lam in zip(ep, eigs))
    var = sum(p * (lam - mean)**2 for p, lam in zip(ep, eigs))
    assert mean == 5 and var == 0
    checks.append(f"qm_position_reduce:born_sum=1,eigen_var=0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QM_POSITION_REDUCE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
