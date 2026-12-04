"""Exact-Q verifier for arXiv:2612.04264 (Diachronic word-sense replicator dynamics)."""
import hashlib
from fractions import Fraction

def main():
    x1, x2 = Fraction(3, 10), Fraction(7, 10)
    f1, f2 = Fraction(5, 4), Fraction(4, 5)
    fbar = x1 * f1 + x2 * f2
    dx1 = x1 * (f1 - fbar)
    dx2 = x2 * (f2 - fbar)
    assert dx1 + dx2 == 0
    fisher_var = x1 * (f1 - fbar) ** 2 + x2 * (f2 - fbar) ** 2
    assert fisher_var > 0
    line = f"fbar={fbar} dx1={dx1} dx2={dx2} fisher_var={fisher_var}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
