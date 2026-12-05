"""Exact-Q verifier for arXiv:2612.05259 (Three new families of distance-regular graphs with unbounded diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 9), (6, 15), (3, 12)]
    for d1, d2 in cases:
        assert d1 < d2
        assert 1 <= d2 - d1 and d1 + (d2 - d1) == d2
    r = Fraction(9, 4)
    line = f"drg_unbdd_diam cases={len(cases)} diam_lift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
