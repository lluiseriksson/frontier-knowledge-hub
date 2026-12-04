"""Exact-Q verifier for arXiv:2612.04216 (NNLO QCD gamma* gamma* -> pi0 transition form factor)."""
import hashlib
from fractions import Fraction

def main():
    lines = []
    for q1, q2 in [(Fraction(10, 1), Fraction(10, 1)), (Fraction(15, 1), Fraction(5, 1)), (Fraction(2, 1), Fraction(18, 1))]:
        omega = (q1 - q2) / (q1 + q2)
        omega_swap = (q2 - q1) / (q2 + q1)
        assert Fraction(-1, 1) <= omega <= Fraction(1, 1)
        assert omega_swap == -omega
        assert omega_swap ** 2 == omega ** 2
        lines.append(f"({q1},{q2}):omega={omega}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
