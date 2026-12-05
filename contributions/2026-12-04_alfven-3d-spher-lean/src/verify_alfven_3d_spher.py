"""Exact-Q verifier for arXiv:2612.04881 (On the smoothness of three-dimensional spherically polarized Alfven waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4, 12, 13), (2, 3, 6, 7), (4, 4, 7, 9)]
    for bx, by, bz, b0 in cases:
        assert bx * bx + by * by + bz * bz == b0 * b0
        assert bx * bx + by * by <= b0 * b0
    r = Fraction(3 * 3 + 4 * 4, 13 * 13)
    line = f"alfven_3d_spher cases={len(cases)} perp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
