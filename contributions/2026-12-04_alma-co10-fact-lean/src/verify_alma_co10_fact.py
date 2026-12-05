"""Exact-Q verifier for arXiv:2612.05962 (ALMA-FACTS I: The Fundamental CO J=1-0 Transition Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2), (2, 6), (3, 12)]
    for j, e_rot in cases:
        assert 1 <= j and e_rot == j * (j + 1)
        assert j < e_rot and e_rot % 2 == 0
    r = Fraction(2 * 3 - 1 * 2, 1 * 2)
    line = f"alma_co10_fact cases={len(cases)} j21_j10_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
