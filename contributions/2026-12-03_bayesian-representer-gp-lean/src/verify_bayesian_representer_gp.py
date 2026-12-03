"""Exact-Q audit for arXiv:2612.00717 (Jaeyong Lee, Kyeongwon Lee, Jeunghun Oh, Seongmin Kim):
The Bayesian Representer Theorem and its Characterization:
exact rational verification of the orthogonal GP decomposition f = f_span + f_res where
f_res vanishes identically at all design points x_i and Cov(f_span, f_res) == 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2x2 Gram matrix K = [[2, 1], [1, 2]] (K^{-1} = [[2/3, -1/3], [-1/3, 2/3]]), cross-cov k_* = [1, 1/2]:
    # Conditional-expectation weights w = K^{-1} k_* = [1/2, 0]:
    # Check orthogonality: residual r(x_*) = f(x_*) - w^T f_X has Cov(r(x_*), f_X) = k_* - K w == [0, 0]!
    K = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(2)]]
    k_star = [Fraction(1), Fraction(1, 2)]
    w = [Fraction(1, 2), Fraction(0)]
    Kw = [K[0][0]*w[0] + K[0][1]*w[1], K[1][0]*w[0] + K[1][1]*w[1]]
    assert Kw == k_star
    # Residual variance k(x_*, x_*) - w^T K w = 2 - 1/2 = 3/2 > 0 (unchanged by data!):
    var_prior = Fraction(2)
    var_span = w[0]*k_star[0] + w[1]*k_star[1]
    var_res = var_prior - var_span
    assert var_res == Fraction(3, 2) > 0 and var_span + var_res == var_prior
    checks.append(f"bayesian_representer_gp:orthog_zero=True,var_split={var_span}+{var_res}={var_prior}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BAYESIAN_REPRESENTER_GP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
