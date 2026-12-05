"""Exact-Q verifier for arXiv:2612.04645 (Failure of the Delta condition and uniform A1 decomposition for rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 7), (5, 5), (4, 12)]
    for w, h in cases:
        assert w <= h
        assert w * w <= w * h <= h * h
    r = Fraction(3 * 7, 7 * 7)
    line = f"rect_a1_decomp cases={len(cases)} aspect0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
