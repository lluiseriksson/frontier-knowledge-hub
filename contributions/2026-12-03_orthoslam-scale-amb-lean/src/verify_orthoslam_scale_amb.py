"""Exact-Q verifier for arXiv:2612.04261 (OrthoSLAM aerial pinhole altitude-scale invariance)."""
import hashlib
from fractions import Fraction

def main():
    f, g, h = Fraction(800, 1), Fraction(40, 1), Fraction(100, 1)
    u0 = f * g / h
    for k in [Fraction(2, 1), Fraction(3, 2), Fraction(5, 1)]:
        assert f * (k * g) / (k * h) == u0
    line = f"u0={u0} scale_invariant=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
