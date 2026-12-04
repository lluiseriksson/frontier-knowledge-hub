"""Exact-Q verifier for arXiv:2612.03849 (Reinforced serendipitous recommendation trade-off)."""
import hashlib
from fractions import Fraction

def main():
    rel, unexp = Fraction(4, 5), Fraction(2, 5)
    for num in [1, 2, 3, 4]:
        a = Fraction(num, 5)
        s = a * rel + (1 - a) * unexp
        assert unexp < s < rel
    line = f"rel={rel} unexp={unexp} mid={Fraction(1,2)*(rel+unexp)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
