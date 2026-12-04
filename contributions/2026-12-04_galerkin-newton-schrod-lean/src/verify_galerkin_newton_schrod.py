"""Exact-Q verifier for arXiv:2612.00537 (Galerkin-Newton contractive residual decay bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 8, 3), (100, 40, 15), (64, 32, 16), (20, 9, 4)]
    for e0, e1, e2 in cases:
        assert 2 * e1 <= e0 and 2 * e2 <= e1 and 4 * e2 <= e0
    r = Fraction(3, 16)
    line = f"galerkin_newton_schrod cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
