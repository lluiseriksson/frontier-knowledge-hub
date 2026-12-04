"""Exact-Q verifier for arXiv:2612.06048 (Randomized incremental tensor-train 3-way storage compression bound)."""
import hashlib
from fractions import Fraction

def main():
    # A 3-way n x n x n tensor has n^3 entries; rank-r TT decomposition stores n*(r^2 + 2*r) entries
    # Whenever r^2 + 2*r < n^2 (e.g. r + 1 < n), TT strictly compresses storage!
    cases = [(10, 2), (16, 3), (20, 4)]
    for n, r_tt in cases:
        tt_sz = n * (r_tt * r_tt + 2 * r_tt)
        full_sz = n * (n * n)
        assert tt_sz < full_sz
    ratio = Fraction(10 * (4 + 4), 1000)
    line = f"rand_inc_tt_dmd cases={len(cases)} comp0={ratio}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
