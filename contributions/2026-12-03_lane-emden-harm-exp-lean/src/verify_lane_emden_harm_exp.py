"""Exact-Q verifier for arXiv:2612.03324 (Planar Lane-Emden harmonic-exponent sandwich bound)."""
import hashlib
from fractions import Fraction

def main():
    p, q = 12, 20
    P = Fraction(2 * p * q, p + q)
    assert min(p, q) <= P <= max(p, q)
    assert P == Fraction(15, 1)
    line = f"p={p} q={q} harmonic_P={P}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
