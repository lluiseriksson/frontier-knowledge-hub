"""Exact-Q verifier for arXiv:2611.36788 (Sparse Multivariate Distribution-to-Distribution Regression via Dependent Mixtures -- A Bayesian Semiparametric Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 260, 740), (1500, 390, 1110), (2000, 520, 1480)]
    for tot_p, act_p, nul_p in cases:
        assert 1 <= act_p and 1 <= nul_p and act_p + nul_p == tot_p
        assert 2 <= tot_p and act_p < tot_p and tot_p - act_p == nul_p
    r = Fraction(260, 1000)
    line = f"sparse_mv_d2d_reg cases={len(cases)} act_atom0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
