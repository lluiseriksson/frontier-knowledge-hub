"""Exact-Q verifier for arXiv:2612.03251 (Hierarchical Conditional Transition Memory chain rule)."""
import hashlib
from fractions import Fraction

def main():
    p1, p2, p3 = Fraction(3, 5), Fraction(2, 3), Fraction(3, 4)
    joint = p1 * p2 * p3
    assert joint <= p1 * p2 <= p1 <= 1
    assert joint == Fraction(3, 10)
    line = f"p1={p1} p12={p1*p2} joint={joint}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
