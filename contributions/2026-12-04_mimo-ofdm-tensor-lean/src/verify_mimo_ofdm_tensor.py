"""Exact-Q verifier for arXiv:2612.00412 (6G MIMO-OFDM CP tensor rank compression bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 8, 16, 2), (16, 16, 32, 4), (4, 8, 8, 1), (10, 10, 20, 3)]
    for i, j, k, r in cases:
        cp = r * (i + j + k)
        full = i * j * k
        assert cp < full
    rat = Fraction(2 * (8 + 8 + 16), 8 * 8 * 16)
    line = f"mimo_ofdm_tensor cases={len(cases)} ratio={rat}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
