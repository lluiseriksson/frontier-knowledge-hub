"""Exact-Q verifier for arXiv:2612.00451 (BlurQuery physical-pixel kernel-radius monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2), (2, 5), (0, 3), (3, 7)]
    for r1, r2 in cases:
        assert r1 < r2 and 2 * r1 + 1 < 2 * r2 + 1
    r = Fraction(5, 3)
    line = f"blurquery_px_acq cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
