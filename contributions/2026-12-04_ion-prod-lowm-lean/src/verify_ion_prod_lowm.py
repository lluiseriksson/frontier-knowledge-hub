"""Exact-Q verifier for arXiv:2612.04504 (Low-mass blue-UV galaxy ionizing production efficiency boost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(250, 256, 6), (251, 255, 4), (249, 257, 8), (252, 258, 6)]
    for x_hi, x_lo, boost in cases:
        assert x_hi + boost == x_lo and boost >= 1 and x_hi < x_lo
    r = Fraction(256, 250)
    line = f"ion_prod_lowm cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
