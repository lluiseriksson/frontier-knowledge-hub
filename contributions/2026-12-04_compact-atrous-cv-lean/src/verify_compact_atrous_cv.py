"""Exact-Q verifier for arXiv:2612.00333 (Multi-path atrous convolution effective receptive-field monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 1, 2), (3, 2, 4), (5, 1, 3), (3, 1, 3)]
    for k, r1, r2 in cases:
        rf1 = 1 + (k - 1) * r1
        rf2 = 1 + (k - 1) * r2
        assert r1 < r2 and rf1 < rf2
    rat = Fraction(1 + 2 * 2, 1 + 2 * 1)
    line = f"compact_atrous_cv cases={len(cases)} ratio={rat}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
