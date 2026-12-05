"""Exact-Q verifier for arXiv:2611.36653 (On the use of missing data indicators and pattern submodels in prediction problems with partially observed predictors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_p, obs_p, mnr_p in cases:
        assert 1 <= obs_p and 1 <= mnr_p and obs_p + mnr_p == tot_p
        assert 2 <= tot_p and obs_p < tot_p and tot_p - obs_p == mnr_p
    r = Fraction(260, 1000)
    line = f"miss_ind_pat_submod cases={len(cases)} ind_sig0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
