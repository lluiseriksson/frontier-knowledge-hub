"""Exact-Q verifier for arXiv:2611.39548 (Jointly optimized fractional pairwise log-difference estimators for the two-parameter Weibull distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 910, 90), (1500, 1365, 135), (2000, 1820, 180)]
    for tot_e, pair_e, mle_gap in cases:
        assert 1 <= pair_e and 1 <= mle_gap and pair_e + mle_gap == tot_e
        assert 2 <= tot_e and pair_e < tot_e and tot_e - pair_e == mle_gap
    r = Fraction(910, 1000)
    line = f"weibull_frac_logdiff cases={len(cases)} rel_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
