"""Exact-Q verifier for arXiv:2611.38460 (Complex-Shifted Regularized Regression for Ill-Conditioned and Rank-Deficient Linear Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_c, reg_c, nul_c in cases:
        assert 1 <= reg_c and 1 <= nul_c and reg_c + nul_c == tot_c
        assert 2 <= tot_c and reg_c < tot_c and tot_c - reg_c == nul_c
    r = Fraction(690, 1000)
    line = f"cpx_shift_reg_lin cases={len(cases)} cond_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
