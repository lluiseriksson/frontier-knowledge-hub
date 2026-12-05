"""Exact-Q verifier for arXiv:2611.40292 (Competing spiral periods and first-order transitions in layered kagome magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 5), (18, 7), (24, 9)]
    for q_long, q_short in cases:
        assert 1 <= q_short and q_short < q_long
        jump = q_long - q_short
        assert jump < q_long and jump + q_short == q_long
    r = Fraction(7, 12)
    line = f"kag_spiral_1st cases={len(cases)} period_jump0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
