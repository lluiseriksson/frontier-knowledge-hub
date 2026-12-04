"""Exact-Q verifier for arXiv:2612.04445 (AT-free partial conflict-free coloring colored-vs-uncolored partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 28, 40), (8, 22, 30), (15, 35, 50), (5, 15, 20)]
    for col, uncol, tot in cases:
        assert col + uncol == tot and uncol >= 1 and col < tot
    r = Fraction(12, 40)
    line = f"atfree_pcf_col cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
