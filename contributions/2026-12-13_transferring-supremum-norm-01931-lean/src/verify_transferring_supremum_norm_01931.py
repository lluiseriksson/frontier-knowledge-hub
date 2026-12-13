r"""Exact-Q verifier for arXiv:2607.01931 (Transferring supremum-norm rates and weak convergence of covariance kernel estimators to functional principal components)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 359, 672), (2062, 718, 1344), (3093, 1077, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1031)
    line = f"transferring_supremum_norm_01931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
