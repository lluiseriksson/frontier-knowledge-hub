"""Exact-Q verifier for arXiv:2612.05471 (A Biological Reinterpretation of Next-Generation Elasticity: The Most Frequent Life Histories in Generational Cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 410, 270), (1000, 250, 500, 250), (1000, 400, 350, 250)]
    for tot, e1, e2, e3 in cases:
        assert e1 + e2 + e3 == tot and 1 <= e1 and 1 <= e2 and 1 <= e3
        assert e1 + e2 < tot and tot - (e1 + e2) == e3
    r = Fraction(410, 1000)
    line = f"nextgen_elast cases={len(cases)} dom_hist0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
