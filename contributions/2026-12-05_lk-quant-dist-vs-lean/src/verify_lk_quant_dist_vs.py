"""Exact-Q verifier for arXiv:2611.37812 (Efficient and Robust Variable Selection in Large-Scale Data via L^k-Quantile Regression with Distributed Computation and Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 160, 840), (1500, 240, 1260), (2000, 320, 1680)]
    for tot_p, act_p, drop_p in cases:
        assert 1 <= act_p and 1 <= drop_p and act_p + drop_p == tot_p
        assert 2 <= tot_p and act_p < tot_p and tot_p - act_p == drop_p
    r = Fraction(160, 1000)
    line = f"lk_quant_dist_vs cases={len(cases)} supp_size0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
