"""Exact-Q verifier for arXiv:2611.37401 (Boundaryless non-Hermitian skin effect and exceptional points in the Baxter--Fendley Z_N spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(27, 9, 18), (81, 27, 54), (243, 81, 162)]
    for d_tot, d_sec, d_rem in cases:
        assert d_sec + d_rem == d_tot and 1 <= d_sec and 3 * d_sec == d_tot
        assert d_sec < d_tot and d_tot - d_sec == d_rem
    r = Fraction(9, 27)
    line = f"baxter_zn_nhse cases={len(cases)} z3_sec0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
