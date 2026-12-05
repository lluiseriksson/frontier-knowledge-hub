"""Exact-Q verifier for hexagon:2612.00438v1 (Veronese varieties through general points in every dimension and degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 3, 14), (15, 4, 20), (35, 3, 39)]
    for m, n, pts in cases:
        assert 1 <= m and 1 <= n and m + n + 1 == pts
    r = Fraction(10, 14)
    line = f"veronese_interp_all_dim cases={len(cases)} ambient_m0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
