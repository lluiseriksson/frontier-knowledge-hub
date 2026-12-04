"""Exact-Q verifier for arXiv:2612.05276 (Biometric deduplication pairwise comparison quadratic growth n*(n-1)/2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 45), (20, 190), (50, 1225), (100, 4950)]
    for n, pairs in cases:
        assert 2 * pairs == n * (n - 1)
    r = Fraction(4950, 100)
    line = f"biometric_dedup cases={len(cases)} cmp_per_id100={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
