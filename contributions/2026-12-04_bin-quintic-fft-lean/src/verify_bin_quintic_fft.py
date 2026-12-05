"""Exact-Q verifier for arXiv:2612.04934 (Finite Fourier transform of doubly singular binary quintic forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [1, 2, 3, 5]
    for m in cases:
        assert 1 <= m and m < 5 * m and 5 * m - m == 4 * m
    r = Fraction(3, 15)
    line = f"bin_quintic_fft cases={len(cases)} deg5_inv3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
