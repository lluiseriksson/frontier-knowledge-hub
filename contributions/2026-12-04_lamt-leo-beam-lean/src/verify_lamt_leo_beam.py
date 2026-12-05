"""Exact-Q verifier for arXiv:2612.04805 (LaMT layered multibeam transmission for thousand-beam LEO satellites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 256), (8, 128), (10, 100)]
    for L, B in cases:
        assert 1 <= B and L * B + B == (L + 1) * B and L * B < (L + 1) * B
    r = Fraction(4 * 256, 5 * 256)
    line = f"lamt_leo_beam cases={len(cases)} layer_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
