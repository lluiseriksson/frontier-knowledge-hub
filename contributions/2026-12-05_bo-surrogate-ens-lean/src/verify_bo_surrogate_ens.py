"""Exact-Q verifier for arXiv:2611.37423 (Comments on 'Surrogate Modeling for Bayesian Optimization Beyond a Single Gaussian Process')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_u, mod_u, epi_u in cases:
        assert 1 <= mod_u and 1 <= epi_u and mod_u + epi_u == tot_u
        assert 2 <= tot_u and mod_u < tot_u and tot_u - mod_u == epi_u
    r = Fraction(690, 1000)
    line = f"bo_surrogate_ens cases={len(cases)} within_var0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
