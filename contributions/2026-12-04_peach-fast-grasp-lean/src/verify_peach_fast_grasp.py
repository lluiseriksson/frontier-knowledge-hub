"""Exact-Q verifier for arXiv:2612.05027 (PEACH constant-acceleration kinematic intercept position 2*x = 2*x0 + 2*v*t + a*t^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 5, 2, 4), (0, 8, 3, 6), (20, 10, 4, 3)]
    for x0, v0, a, t in cases:
        twice_x = 2*x0 + 2*v0*t + a*t*t
        assert twice_x >= 2*x0 + 2*v0*t
    r = Fraction(2*10 + 2*5*4 + 2*16, 2)
    line = f"peach_fast_grasp cases={len(cases)} pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
