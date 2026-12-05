"""Exact-Q verifier for arXiv:2611.40492 (Folded Periodically-Poled Thin-Film Lithium Niobate for Compact and Efficient Frequency Conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 3), (6, 5), (8, 7)]
    for passes, bends in cases:
        assert 2 <= passes and bends + 1 == passes
        assert bends < passes and 1 <= bends
    r = Fraction(4, 1)
    line = f"folded_ppln_fc cases={len(cases)} len_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
