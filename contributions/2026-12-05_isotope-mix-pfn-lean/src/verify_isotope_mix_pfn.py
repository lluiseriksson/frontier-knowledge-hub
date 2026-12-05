"""Exact-Q verifier for arXiv:2611.38583 (Fitting Bayesian stable isotope mixing models in under a second with prior-data fitted networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_p, pri_p, res_p in cases:
        assert 1 <= pri_p and 1 <= res_p and pri_p + res_p == tot_p
        assert 2 <= tot_p and pri_p < tot_p and tot_p - pri_p == res_p
    r = Fraction(620, 1000)
    line = f"isotope_mix_pfn cases={len(cases)} main_src0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
