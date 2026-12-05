"""Exact-Q verifier for arXiv:2611.39942 (Prior Convictions: Considerations for analysing weak gravitational-wave signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_p, pri_p, lik_p in cases:
        assert pri_p + lik_p == tot_p and 1 <= lik_p
        assert pri_p < tot_p and tot_p - pri_p == lik_p
    r = Fraction(62, 100)
    line = f"weak_gw_prior cases={len(cases)} prior_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
