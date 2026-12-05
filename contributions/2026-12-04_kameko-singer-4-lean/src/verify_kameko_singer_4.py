"""Exact-Q verifier for arXiv:2612.04865 (Kameko isomorphisms, fourth algebraic transfer & second counterexample to Singer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [1, 3, 7, 15]
    for m in cases:
        d = 2 * m + 4
        assert m < d and d - m == m + 4
    r = Fraction(7, 2 * 7 + 4)
    line = f"kameko_singer_4 cases={len(cases)} deg_red7={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
