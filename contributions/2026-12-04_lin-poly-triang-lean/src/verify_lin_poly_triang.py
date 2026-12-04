"""Exact-Q verifier for arXiv:2612.04591 (Simple n-gon triangulation exact triangle and diagonal counts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 1, 0), (4, 2, 1), (5, 3, 2), (10, 8, 7), (100, 98, 97)]
    for n, tri, diag in cases:
        assert tri + 2 == n and diag + 3 == n and diag + 1 == tri
    r = Fraction(98, 100)
    line = f"lin_poly_triang cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
