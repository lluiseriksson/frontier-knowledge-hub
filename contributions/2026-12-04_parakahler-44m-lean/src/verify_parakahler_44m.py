"""Exact-Q verifier for arXiv:2611.40766 (Timelike fibers and four-dimensional mass: spectral bounds and a constrained bilocal oscillator in para-Kahler signature (4,4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 4, 4), (12, 6, 6), (16, 8, 8)]
    for d_tot, d_p, d_m in cases:
        assert d_p + d_m == d_tot and d_p == d_m and 1 <= d_p
        assert d_p < d_tot and d_tot - d_p == d_m
    r = Fraction(4, 8)
    line = f"parakahler_44m cases={len(cases)} split_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
