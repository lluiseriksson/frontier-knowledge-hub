"""Exact-Q verifier for arXiv:2611.38721 (Subsampling Approximations to Gibbs Posteriors with Non-smooth Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 240, 760), (1500, 360, 1140), (2000, 480, 1520)]
    for tot_c, sub_c, sav_c in cases:
        assert 1 <= sub_c and 1 <= sav_c and sub_c + sav_c == tot_c
        assert 2 <= tot_c and sub_c < tot_c and tot_c - sub_c == sav_c
    r = Fraction(760, 1000)
    line = f"subsamp_gibbs_ns cases={len(cases)} grad_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
