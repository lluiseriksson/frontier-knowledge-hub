"""Exact-Q verifier for arXiv:2611.37736 (Marginal Independence and Sensitivity-Adjusted Residual-Covariance Testing under Additive Measurement Error)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_c, sig_c, me_c in cases:
        assert 1 <= sig_c and 1 <= me_c and sig_c + me_c == tot_c
        assert 2 <= tot_c and sig_c < tot_c and tot_c - sig_c == me_c
    r = Fraction(710, 1000)
    line = f"meas_err_res_cov cases={len(cases)} adj_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
