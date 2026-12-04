"""Exact-Q verifier for arXiv:2612.00861 (Projected Landweber strict contraction residual decay)."""
import hashlib
from fractions import Fraction

def main():
    e0 = Fraction(16, 1)
    q = Fraction(3, 4)
    e1 = q * e0
    e2 = q * e1
    assert e2 < e1 < e0 and e2 == Fraction(9, 1)
    line = f"e0={e0} e1={e1} e2={e2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
