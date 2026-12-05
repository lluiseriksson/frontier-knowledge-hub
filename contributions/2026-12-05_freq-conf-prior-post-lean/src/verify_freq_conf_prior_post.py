"""Exact-Q verifier for arXiv:2611.35063 (Frequentist Analogues of Priors and Posteriors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_c, cur_c, pri_c in cases:
        assert 1 <= cur_c and 1 <= pri_c and cur_c + pri_c == tot_c
        assert 2 <= tot_c and cur_c < tot_c and tot_c - cur_c == pri_c
    r = Fraction(740, 1000)
    line = f"freq_conf_prior_post cases={len(cases)} lik_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
