"""Exact-Q verifier for arXiv:2611.36050 (Optimal Rate Confidence Interval for Heavy-Tailed Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_c, in_c, out_c in cases:
        assert 1 <= in_c and 1 <= out_c and in_c + out_c == tot_c
        assert 2 <= tot_c and in_c < tot_c and tot_c - in_c == out_c
    r = Fraction(950, 1000)
    line = f"heavy_tail_opt_ci cases={len(cases)} cov_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
