"""Exact-Q verifier for arXiv:2612.03280 (Regularized Tikhonov inversion of proton-proton source)."""
import hashlib
from fractions import Fraction

def filt(s2: Fraction, lam: Fraction) -> Fraction:
    return s2 / (s2 + lam)

def main():
    s2 = Fraction(9, 4)
    prev = Fraction(2, 1)
    for lam in [Fraction(1, 10), Fraction(1, 2), Fraction(2, 1), Fraction(10, 1)]:
        f = filt(s2, lam)
        assert Fraction(0, 1) < f < Fraction(1, 1)
        assert f < prev
        prev = f
    line = f"s2={s2} f(0.5)={filt(s2, Fraction(1,2))} f(2)={filt(s2, Fraction(2,1))}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
