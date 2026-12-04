"""Exact-Q verifier for arXiv:2612.02132 (GA2M pairwise interaction mixed-difference isolation)."""
import hashlib
from fractions import Fraction

def main():
    f0 = Fraction(3, 1)
    g1 = lambda x: 2 * x + 1
    g2 = lambda y: -3 * y + 5
    h12 = lambda x, y: Fraction(1, 2) * x * y
    f = lambda x, y: f0 + g1(x) + g2(y) + h12(x, y)
    a, b, c, d = Fraction(1, 1), Fraction(4, 1), Fraction(2, 1), Fraction(5, 1)
    mix_f = f(a, c) - f(a, d) - f(b, c) + f(b, d)
    mix_h = h12(a, c) - h12(a, d) - h12(b, c) + h12(b, d)
    assert mix_f == mix_h == Fraction(9, 2)
    line = f"mix_f={mix_f} mix_h={mix_h}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
