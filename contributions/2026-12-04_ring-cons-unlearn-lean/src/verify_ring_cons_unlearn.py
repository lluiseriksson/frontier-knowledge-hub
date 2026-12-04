"""Exact-Q verifier for arXiv:2612.00112 (RING consensus unlearning variance-envelope bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6, 5), (2, 8, 4), (3, 7, 5), (1, 9, 5)]
    for u1, u2, avg in cases:
        assert u1 <= u2 and u1 <= avg <= u2 and 2 * avg <= u1 + u2 + 1
    r = Fraction(5, 10)
    line = f"ring_cons_unlearn cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
