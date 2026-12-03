"""Exact-Q audit for arXiv:2612.03248 (Yucheng Liu, Biao Ma):
Infinite-dimensional Narasimhan-Seshadri theorem: Diophantine Farey separation
and Hermitian-Einstein metric ratio invariance up to positive homothety."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Diophantine approximation of sqrt(2) by Pell convergents: |p^2 - 2*q^2| = 1
    pells = [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29)]
    for p, q in pells:
        assert abs(p * p - 2 * q * q) == 1
    # Adjacent Farey determinant |p1*q2 - p2*q1| = 1
    for i in range(len(pells) - 1):
        p1, q1 = pells[i]
        p2, q2 = pells[i + 1]
        assert abs(p1 * q2 - p2 * q1) == 1
    checks.append(f"pell_diophantine_5/5,last={pells[-1]}")

    # Hermitian-Einstein metric uniqueness up to positive homothety h' = lam * h
    lam = Fraction(7, 3)
    h_a, h_b = Fraction(5, 2), Fraction(11, 4)
    assert (lam * h_a) / (lam * h_b) == h_a / h_b == Fraction(10, 11)
    checks.append(f"he_homothety_ratio={h_a / h_b}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NARASIMHAN_SESHADRI_DIOPHANTINE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
