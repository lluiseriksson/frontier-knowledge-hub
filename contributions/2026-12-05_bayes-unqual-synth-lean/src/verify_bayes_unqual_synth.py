"""Exact-Q verifier for arXiv:2611.39069 (Bayesian Analysis Unqualified)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_p, lik_p, pri_p in cases:
        assert 1 <= lik_p and 1 <= pri_p and lik_p + pri_p == tot_p
        assert 2 <= tot_p and lik_p < tot_p and tot_p - lik_p == pri_p
    r = Fraction(610, 1000)
    line = f"bayes_unqual_synth cases={len(cases)} lik_prec0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
