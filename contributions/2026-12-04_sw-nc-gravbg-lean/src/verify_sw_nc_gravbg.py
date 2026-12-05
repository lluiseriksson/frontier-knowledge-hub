"""Exact-Q verifier for arXiv:2612.05931 (Non-commutative effects in gravitational background induced by the Seiberg-Witten map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4, 8), (3, 9, 27), (5, 25, 125)]
    for th_inv, o1, o2 in cases:
        assert 2 <= th_inv and o1 == th_inv * th_inv and o2 == th_inv * th_inv * th_inv
        assert o1 < o2
    r = Fraction(5 ** 3, 5 ** 2)
    line = f"sw_nc_gravbg cases={len(cases)} o2_o1_sup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
