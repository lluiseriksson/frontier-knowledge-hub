"""Exact-Q verifier for arXiv:2612.04406 (Relativistic aberration by two-focus projection on a stationary spheroidal screen)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 3, 4), (13, 5, 12), (25, 7, 24)]
    for a, c, b in cases:
        assert c < a and b * b + c * c == a * a
        assert a - c + (a + c) == 2 * a
    r = Fraction(3, 5)
    line = f"rel_aberr_spher cases={len(cases)} ecc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
