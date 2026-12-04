"""Exact-Q verifier for arXiv:2612.04451 (Leaky ReLU Reluplex two-regime piecewise linear monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(-10, -2, 1, 10), (-5, 0, 1, 10), (0, 6, 1, 10), (2, 9, 1, 10)]
    for x1, x2, a, d in cases:
        # scaled by d: f_d(x) = d*x if x>=0 else a*x
        f1 = d * x1 if x1 >= 0 else a * x1
        f2 = d * x2 if x2 >= 0 else a * x2
        assert x1 <= x2 and f1 <= f2
    r = Fraction(1, 10)
    line = f"reluplex_leaky cases={len(cases)} alpha={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
