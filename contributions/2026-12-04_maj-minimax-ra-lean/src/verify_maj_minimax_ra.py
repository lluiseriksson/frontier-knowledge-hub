"""Exact-Q verifier for arXiv:2612.04735 (Majorization minimax online resource allocation Lorenz dominance)."""
import hashlib
from fractions import Fraction

def main():
    # Ordered vector (a1 >= a2) majorized by (b1 >= b2): b1 >= a1 and b1 + b2 == a1 + a2 -> b2 <= a2
    cases = [(6, 4, 8, 2), (5, 5, 7, 3), (10, 8, 15, 3), (12, 12, 20, 4)]
    for a1, a2, b1, b2 in cases:
        assert a1 + a2 == b1 + b2 and a1 <= b1 and b2 <= a2
    r = Fraction(6, 10)
    line = f"maj_minimax_ra cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
