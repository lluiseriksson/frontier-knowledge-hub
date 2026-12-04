"""Exact-Q verifier for arXiv:2612.01565 (Battle Royale safe-zone quadratic area contraction)."""
import hashlib
from fractions import Fraction

def main():
    r1, r2 = 1000, 400
    assert r2 * r2 < r1 * r1
    area_ratio = Fraction(r2 * r2, r1 * r1)
    assert area_ratio == Fraction(4, 25)
    density_mult = Fraction(r1 * r1, r2 * r2)
    assert density_mult == Fraction(25, 4)
    line = f"R:{r1}->{r2} area_frac={area_ratio} density_mult={density_mult}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
