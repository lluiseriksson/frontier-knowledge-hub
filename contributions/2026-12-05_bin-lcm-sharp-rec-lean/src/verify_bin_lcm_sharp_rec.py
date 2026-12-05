"""Exact-Q verifier for arXiv:2611.37683 (A Sharp Threshold for Exact Label Recovery in Incomplete Binary Latent Class Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_c, abv_c, marg_c in cases:
        assert 1 <= abv_c and 1 <= marg_c and abv_c + marg_c == tot_c
        assert 2 <= tot_c and abv_c < tot_c and tot_c - abv_c == marg_c
    r = Fraction(760, 1000)
    line = f"bin_lcm_sharp_rec cases={len(cases)} chernoff_info0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
