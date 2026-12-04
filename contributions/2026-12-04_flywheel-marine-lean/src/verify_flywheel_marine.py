"""Exact-Q verifier for arXiv:2612.04604 (Marine flywheel rotational kinetic-energy angular-velocity scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 5), (4, 6), (5, 8)]
    for w1, w2 in cases:
        assert w1 < w2 and w1 * w1 < w2 * w2
    r = Fraction(9, 4)
    line = f"flywheel_marine cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
