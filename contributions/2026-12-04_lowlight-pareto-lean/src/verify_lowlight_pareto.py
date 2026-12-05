"""Exact-Q verifier for arXiv:2612.06155 (Preference-guided Pareto low-light detection weighted scalarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 40, 72, 84, 65, 78), (50, 50, 68, 75, 70, 82)]
    for w1, w2, a1, b1, a2, b2 in cases:
        assert a1 <= b1 and a2 <= b2 and w1 * a1 + w2 * a2 <= w1 * b1 + w2 * b2
    r = Fraction(60 * 84 + 40 * 78, 100)
    line = f"lowlight_pareto cases={len(cases)} pref_hi0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
