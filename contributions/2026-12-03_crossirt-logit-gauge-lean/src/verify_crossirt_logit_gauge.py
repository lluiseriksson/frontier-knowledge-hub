"""Exact-Q verifier for arXiv:2612.04148 (CrossIRT Item Response Theory logit gauge invariance)."""
import hashlib
from fractions import Fraction

def main():
    a = Fraction(3, 2)
    theta1, theta2 = Fraction(4, 5), Fraction(7, 5)
    b = Fraction(1, 2)
    shift = Fraction(11, 3)
    assert a * (theta1 - b) < a * (theta2 - b)
    assert a * ((theta1 + shift) - (b + shift)) == a * (theta1 - b)
    line = f"z1={a*(theta1-b)} z2={a*(theta2-b)} shifted_eq=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
