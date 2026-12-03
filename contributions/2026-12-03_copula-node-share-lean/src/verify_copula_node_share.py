"""Exact-Q audit for arXiv:2612.00629 (Bowen Sun, Haizhong Zheng, Beidi Chen, Chaowei Xiao):
Copula: Sound Sharing of Stochastic Nodes Across Runs of Agentic Systems:
exact rational verification of the experimental-design variance law under positive correlation Cov(X,Y) > 0:
Var(X - Y) = Var(X) + Var(Y) - 2*Cov(X,Y) < Var(X) + Var(Y) (A/B diff improves!) while
Var((X + Y)/2) = (Var(X) + Var(Y) + 2*Cov(X,Y))/4 > (Var(X) + Var(Y))/4 (replicate mean worsens!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact bivariate model with Var(X) = 4, Var(Y) = 4, Cov(X, Y) = 3 > 0 (positive shared-sample correlation):
    vX, vY, cov = Fraction(4), Fraction(4), Fraction(3)
    var_diff_shared = vX + vY - 2 * cov
    var_diff_indep  = vX + vY
    var_mean_shared = (vX + vY + 2 * cov) / 4
    var_mean_indep  = (vX + vY) / 4
    assert var_diff_shared == 2 < 8 == var_diff_indep
    assert var_mean_shared == Fraction(7, 2) > 2 == var_mean_indep
    checks.append(f"copula_node_share:diff_var={var_diff_shared}<{var_diff_indep},mean_var={var_mean_shared}>{var_mean_indep}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COPULA_NODE_SHARE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
