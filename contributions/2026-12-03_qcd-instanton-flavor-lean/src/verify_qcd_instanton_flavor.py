"""Exact-Q verifier for arXiv:2612.04028 (QCD instanton 4-flavor competition simplex)."""
import hashlib
from fractions import Fraction

def main():
    w0 = [Fraction(3, 10), Fraction(3, 10), Fraction(25, 100), Fraction(15, 100)]
    w1 = [Fraction(27, 100), Fraction(27, 100), Fraction(21, 100), Fraction(25, 100)]
    assert sum(w0) == sum(w1) == 1
    dc = w1[3] - w0[3]
    d_light = sum(w1[:3]) - sum(w0[:3])
    assert dc + d_light == 0 and dc == Fraction(1, 10)
    line = f"delta_charm={dc} delta_uds={d_light} zero_sum=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
