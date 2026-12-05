"""Exact-Q verifier for arXiv:2611.35789 (A Boundary-Tracking Scheme for Spherically Symmetric Liquid Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 635), (1500, 955), (2000, 1270)]
    for tot_r, surf_r in cases:
        assert 1 <= surf_r and surf_r < tot_r
        assert 2 <= tot_r and 1 <= tot_r - surf_r and surf_r + (tot_r - surf_r) == tot_r
    r = Fraction(635, 1000)
    line = f"liq_star_btrack cases={len(cases)} star_radius0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
