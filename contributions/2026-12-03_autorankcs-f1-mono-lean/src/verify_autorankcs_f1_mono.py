"""Exact-Q verifier for arXiv:2612.04124 (AutoRankCS clustering precision-recall F1 dominance)."""
import hashlib
from fractions import Fraction

def f1(p: Fraction, r: Fraction) -> Fraction:
    return 2 * p * r / (p + r)

def main():
    p1, r1 = Fraction(7, 10), Fraction(3, 5)
    p2, r2 = Fraction(4, 5), Fraction(3, 4)
    assert f1(p1, r1) < f1(p2, r2)
    line = f"F1_1={f1(p1,r1)} F1_2={f1(p2,r2)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
