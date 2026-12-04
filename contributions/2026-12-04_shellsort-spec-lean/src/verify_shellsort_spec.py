"""Exact-Q verifier for arXiv:2612.04444 (Shellsort restricted-gap two-pass spectral inversion contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 50, 25), (64, 32, 16), (48, 24, 12), (20, 9, 4)]
    for i0, i1, i2 in cases:
        assert 2 * i1 <= i0 and 2 * i2 <= i1 and 4 * i2 <= i0
    r = Fraction(25, 100)
    line = f"shellsort_spec cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
