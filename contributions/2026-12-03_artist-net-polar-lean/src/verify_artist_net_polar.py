"""Exact-Q verifier for arXiv:2612.03582 (Social media artist ranking net polarity enclosure)."""
import hashlib
from fractions import Fraction

def main():
    p, n = 72, 18
    pol = Fraction(p - n, p + n)
    assert Fraction(-1, 1) <= pol <= Fraction(1, 1)
    assert pol == Fraction(3, 5)
    line = f"pos={p} neg={n} net_polarity={pol}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
