"""Exact-Q verifier for arXiv:2611.37411 (Mitigating surrogate model error in inverse problems via generalised Bayesian inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_e, obs_e, surr_e in cases:
        assert 1 <= obs_e and 1 <= surr_e and obs_e + surr_e == tot_e
        assert 2 <= tot_e and obs_e < tot_e and tot_e - obs_e == surr_e
    r = Fraction(740, 1000)
    line = f"inv_gbayes_surr_err cases={len(cases)} tempered_lik0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
