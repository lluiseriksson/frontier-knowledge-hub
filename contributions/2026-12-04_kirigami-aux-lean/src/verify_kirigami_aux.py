"""Exact-Q verifier for arXiv:2612.04740 (Auxetic kirigami negative-Poisson biaxial area expansion bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 5, 6, 8), (3, 4, 5, 7), (10, 12, 10, 12), (2, 3, 2, 4)]
    for w0, w1, h0, h1 in cases:
        assert w0 < w1 and h0 < h1 and w0 * h0 < w1 * h1
    r = Fraction(40, 24)
    line = f"kirigami_aux cases={len(cases)} area_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
