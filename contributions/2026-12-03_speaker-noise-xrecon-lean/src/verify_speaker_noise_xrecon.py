"""Exact-Q verifier for arXiv:2612.01910 (Noise disentanglement via cross-reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    s1, n1 = Fraction(7, 5), Fraction(-2, 5)
    s2, n2 = Fraction(-3, 5), Fraction(4, 5)
    y1, y2 = s1 + n1, s2 + n2
    y12, y21 = s1 + n2, s2 + n1
    assert y12 + y21 == y1 + y2
    assert y12 - y2 == s1 - s2
    assert y1 - y21 == s1 - s2
    line = f"y1+y2={y1+y2} y12+y21={y12+y21} s1-s2={s1-s2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
