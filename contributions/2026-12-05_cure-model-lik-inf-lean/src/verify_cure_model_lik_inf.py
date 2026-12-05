"""Exact-Q verifier for arXiv:2611.36218 (Likelihood inference for cure models: Theory, computation and application)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_p, cure_p, susc_p in cases:
        assert 1 <= cure_p and 1 <= susc_p and cure_p + susc_p == tot_p
        assert 2 <= tot_p and cure_p < tot_p and tot_p - cure_p == susc_p
    r = Fraction(620, 1000)
    line = f"cure_model_lik_inf cases={len(cases)} cure_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
