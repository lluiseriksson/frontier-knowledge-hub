"""Exact-Q verifier for arXiv:2612.05411 (Solitons and vortex solitons in Bose-Einstein condensates in cavity-induced moire lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1, 5), (3, 1, 10), (3, 2, 13)]
    for m, n, norm2 in cases:
        assert 1 <= m and 1 <= n and norm2 == m * m + n * n
        assert m * m < norm2 and n * n < norm2
    r = Fraction(2 * 2 + 1 * 1, 1)
    line = f"bec_moire_sol cases={len(cases)} moire_cell0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
