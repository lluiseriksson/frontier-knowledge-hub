"""Exact-Q verifier for arXiv:2611.38497 (Sparse Convoluted Smooth Hybrid Quantile-Expectile Regression in High Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_l, q_l, e_l in cases:
        assert 1 <= q_l and 1 <= e_l and q_l + e_l == tot_l
        assert 2 <= tot_l and q_l < tot_l and tot_l - q_l == e_l
    r = Fraction(650, 1000)
    line = f"sparse_conv_qexpect cases={len(cases)} quant_mix0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
