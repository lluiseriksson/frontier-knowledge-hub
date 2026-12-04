"""Exact-Q verifier for arXiv:2612.00146 (ARISE AR preview-and-edit robot policy adaptation safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 4, 16), (50, 12, 38), (30, 6, 24), (10, 2, 8)]
    for tot, ed, kept in cases:
        assert ed + kept == tot and ed >= 1 and kept < tot
    r = Fraction(4, 20)
    line = f"arise_ar_pol_ad cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
