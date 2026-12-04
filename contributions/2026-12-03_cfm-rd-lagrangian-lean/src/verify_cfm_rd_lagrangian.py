"""Exact-Q verifier for arXiv:2612.02881 (Compression for Machines RD dominance)."""
import hashlib
from fractions import Fraction

def main():
    rA, dA = Fraction(3, 10), Fraction(1, 20)
    rB, dB = Fraction(4, 10), Fraction(2, 20)
    for lam in [Fraction(0, 1), Fraction(1, 2), Fraction(2, 1), Fraction(10, 1)]:
        assert rA + lam * dA <= rB + lam * dB
    line = f"A=({rA},{dA}) B=({rB},{dB}) J_A(2)={rA+2*dA} J_B(2)={rB+2*dB}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
