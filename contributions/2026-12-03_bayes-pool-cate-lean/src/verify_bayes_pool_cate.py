"""Exact-Q audit for arXiv:2612.01966 (Tomohiro Ohigashi, Shonosuke Sugasawa):
Averaging Conditional Treatment Effects within Strata via Bayesian Partial Pooling of Covariate
Distributions:
exact rational verification of Dirichlet-multinomial partial-pooling covariate standardization:
posterior stratum weights p_hat_j = (n_j + alpha * pi_j) / (n + alpha) preserve exact simplex sum
sum_j p_hat_j == 1, strictly lie between empirical n_j/n and pooled prior pi_j, and yield shrinkage
factor w_prior(n) = alpha / (n + alpha) strictly decreasing to 0 as stratum sample size n grows!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3 covariate levels within a stratum: empirical counts (1, 2, 7) (n=10), pooled prior (1/3, 1/3, 1/3):
    counts = [1, 2, 7]
    n = sum(counts)
    prior = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    alpha = Fraction(5)
    post = [(c + alpha * pi) / (n + alpha) for c, pi in zip(counts, prior)]
    assert sum(post) == Fraction(1)
    for c, pi, ph in zip(counts, prior, post):
        emp = Fraction(c, n)
        lo, hi = min(emp, pi), max(emp, pi)
        assert lo < ph < hi
    # Shrinkage weight alpha/(n + alpha) strictly decreases as stratum size n grows (5 -> 10 -> 20 -> 50):
    ws = [alpha / (ns + alpha) for ns in (5, 10, 20, 50)]
    for i in range(len(ws) - 1):
        assert ws[i] > ws[i + 1] > 0
    checks.append("bayes_pool_cate:simplex_sum=1/1,strict_shrink=3/3,n_decay=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BAYES_POOL_CATE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
