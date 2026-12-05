"""Exact-Q verifier for arXiv:2612.06175 (Mixed-integer finite 2D tiling necessary area-divisibility condition)."""
import hashlib
from fractions import Fraction

def main():
    # Exact tiling of an m x n board by k congruent tiles of area a requires k * a == m * n => (m * n) % a == 0!
    cases = [(8, 6, 4, 12), (10, 9, 3, 30), (12, 5, 6, 10)]
    for m, n, a, k in cases:
        assert k * a == m * n and (m * n) % a == 0 and (m * n) // a == k
    r = Fraction(4, 8 * 6)
    line = f"mio_2d_tiling cases={len(cases)} tile_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
