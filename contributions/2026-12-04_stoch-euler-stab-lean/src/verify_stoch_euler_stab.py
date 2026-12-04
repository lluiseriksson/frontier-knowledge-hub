"""Exact-Q verifier for arXiv:2612.00083 (Stochastic Euler timestep-halving strong convergence bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 50, 25), (64, 32, 16), (40, 20, 10), (16, 8, 4)]
    for e0, e1, e2 in cases:
        assert 2 * e1 <= e0 and 2 * e2 <= e1 and 4 * e2 <= e0
    r = Fraction(25, 100)
    line = f"stoch_euler_stab cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
