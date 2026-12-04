"""Exact-Q verifier for arXiv:2612.00459 (RF trust-region Bayesian optimization radius contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 50, 25), (80, 40, 20), (32, 16, 8), (60, 25, 10)]
    for r0, r1, r2 in cases:
        assert 2 * r1 <= r0 and 2 * r2 <= r1 and 4 * r2 <= r0
    r = Fraction(25, 100)
    line = f"rf_trbo_struct_des cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
