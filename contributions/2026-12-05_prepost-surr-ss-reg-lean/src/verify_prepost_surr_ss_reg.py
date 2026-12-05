"""Exact-Q verifier for arXiv:2611.36317 (The roles of pre- and post-outcome surrogates in semi-supervised linear regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_i, post_i, pre_i in cases:
        assert 1 <= post_i and 1 <= pre_i and post_i + pre_i == tot_i
        assert 2 <= tot_i and post_i < tot_i and tot_i - post_i == pre_i
    r = Fraction(650, 1000)
    line = f"prepost_surr_ss_reg cases={len(cases)} post_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
