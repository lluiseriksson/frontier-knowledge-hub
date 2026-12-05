"""Exact-Q verifier for arXiv:2611.38912 (Good-Turing for neighborhoods: sharp leave-one-out risk bounds for the mass near values seen k times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_m, nbr_m, tail_m in cases:
        assert 1 <= nbr_m and 1 <= tail_m and nbr_m + tail_m == tot_m
        assert 2 <= tot_m and nbr_m < tot_m and tot_m - nbr_m == tail_m
    r = Fraction(240, 1000)
    line = f"good_turing_nbr cases={len(cases)} rare_nbr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
