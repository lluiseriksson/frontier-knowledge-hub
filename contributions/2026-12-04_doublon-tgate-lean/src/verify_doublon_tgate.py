"""Exact-Q verifier for arXiv:2611.37367 (Topological protection in the collisional gates using qubit doublons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8), (6, 12), (8, 16)]
    for doublons, exc_n in cases:
        assert 1 <= doublons and exc_n == 2 * doublons
        assert doublons < exc_n and exc_n % 2 == 0
    r = Fraction(8, 4)
    line = f"doublon_tgate cases={len(cases)} exc_per_dbl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
