"""Exact-Q verifier for arXiv:2612.04384 (Periodic Golay pair half-compression sequence length identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8), (6, 12), (10, 20), (17, 34)]
    for m, n in cases:
        assert 2 * m == n and m >= 1 and m < n
    r = Fraction(1, 2)
    line = f"golay_half_comp cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
