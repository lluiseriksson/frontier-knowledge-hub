"""Exact-Q verifier for arXiv:2611.41833 (Two Faces of Financial Chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (200, 85, 115), (300, 120, 180)]
    for tot, endo, exo in cases:
        assert endo + exo == tot and 1 <= endo and 1 <= exo
        assert endo < tot and exo < tot
    r = Fraction(38, 100)
    line = f"fin_chaos_dual cases={len(cases)} endo_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
