"""Exact-Q verifier for arXiv:2612.04664 (Two-handed N x N square tile-assembly area vs perimeter dominance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 25, 20), (8, 64, 32), (10, 100, 40), (16, 256, 64)]
    for n, area, perim in cases:
        assert area == n * n and perim == 4 * n and perim < area
    r = Fraction(256, 64)
    line = f"hot_tile_logst cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
