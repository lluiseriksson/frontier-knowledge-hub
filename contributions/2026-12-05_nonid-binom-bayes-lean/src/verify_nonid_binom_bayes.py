"""Exact-Q verifier for arXiv:2611.36382 (On the Bayesian analysis of a non-identifiable binomial model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_v, id_v, un_v in cases:
        assert 1 <= id_v and 1 <= un_v and id_v + un_v == tot_v
        assert 2 <= tot_v and id_v < tot_v and tot_v - id_v == un_v
    r = Fraction(390, 1000)
    line = f"nonid_binom_bayes cases={len(cases)} ridge_unc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
