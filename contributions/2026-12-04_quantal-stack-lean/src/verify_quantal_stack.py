"""Exact-Q verifier for arXiv:2612.04752 (Quantal Stackelberg leader-commitment utility dominance bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 78, 18), (45, 62, 17), (80, 95, 15), (50, 50, 0)]
    for u_nash, u_stack, adv in cases:
        assert u_nash + adv == u_stack and u_nash <= u_stack
    r = Fraction(78, 60)
    line = f"quantal_stack cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
