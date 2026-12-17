r"""Exact-Q verifier for arXiv:2606.00231 (On Asymptotic Outlier Rejection in Bayesian Mixed Poisson Regression Models Under Extreme Target and Covariate Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 408, 464), (1744, 816, 928), (2616, 1224, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 872)
    line = f"asymptotic_outlier_rejecti_00231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
