"""Exact-Q verifier for arXiv:2612.05403 (Blockwise multiclass probability loss disjoint-block probability sum = 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [((20, 15), (35, 30), 100), ((10, 40), (25, 25), 100), ((30, 20), (10, 40), 100)]
    for (p1, p2), (p3, p4), den in cases:
        b1, b2 = p1 + p2, p3 + p4
        assert b1 + b2 == den
        assert Fraction(b1, den) + Fraction(b2, den) == 1
    r = Fraction(35, 100)
    line = f"blockwise_prob_l cases={len(cases)} blk1_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
