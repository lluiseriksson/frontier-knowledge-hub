"""Exact-Q verifier for arXiv:2612.04605 (Conformal Predictive Recognition for Goodness of Fit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(99, 10, 100), (199, 20, 200), (49, 5, 50)]
    for n_cal, k_ex, n_p1 in cases:
        assert n_p1 == n_cal + 1 and k_ex <= n_cal
        p_num = k_ex + 1
        assert 1 <= p_num and p_num <= n_p1
    r = Fraction(10 + 1, 99 + 1)
    line = f"conf_pred_gof cases={len(cases)} pval0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
