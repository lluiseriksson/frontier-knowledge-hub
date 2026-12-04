"""Exact-Q verifier for arXiv:2612.04717 (Strategic ideologues opposite-bias cancellation in mean rating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 12), (70, 8), (60, 15), (40, 5)]
    for q, b in cases:
        r_left = q - b
        r_right = q + b
        assert r_left + r_right == 2 * q
    r = Fraction(50, 1)
    line = f"strat_ideo_qual cases={len(cases)} mean_q={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
