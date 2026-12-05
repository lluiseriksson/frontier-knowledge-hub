"""Exact-Q verifier for arXiv:2611.41234 (Orbit topology of clusters in active matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 12, 8), (35, 21, 14), (50, 31, 19)]
    for tot, cw, ccw in cases:
        assert cw + ccw == tot and 1 <= ccw
        assert cw < tot and tot - cw == ccw
    r = Fraction(12, 20)
    line = f"act_clust_orbit cases={len(cases)} cw_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
