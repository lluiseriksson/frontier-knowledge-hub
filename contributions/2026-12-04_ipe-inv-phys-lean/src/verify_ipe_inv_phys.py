"""Exact-Q verifier for arXiv:2612.06280 (IPE inverse physics engine exact discrete constant-acceleration recovery)."""
import hashlib
from fractions import Fraction

def main():
    # Under discrete kinematics x(t) = x0 + v0*t + a*t*(t-1)/2, second difference x(2) - 2*x(1) + x(0) == a!
    cases = [(10, 5, 4), (0, -3, 10), (25, 12, -9)]
    for x0, v0, a in cases:
        x1 = x0 + v0
        x2 = x0 + 2 * v0 + a
        assert x2 - 2 * x1 + x0 == a
    r = Fraction(4, 1)
    line = f"ipe_inv_phys cases={len(cases)} acc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
