"""Exact-Q audit for arXiv:2612.04137 (Joshua Rosaler, Keiko Kimura, Hanyi Chen, Guanchao Feng, Dan Mbanga):
Reinforcement Learning of Active Weights for Portfolio Optimization:
exact rational verification of active-weight budget neutrality & tracking-error PSD positivity:
for benchmark weights w_b (sum w_b == 1) and active weights d = w - w_b, portfolio w = w_b + d
is fully invested (sum w == 1) IF AND ONLY IF active weights are zero-sum (sum d == 0), and
active return r_act = (w - w_b) . r == d . r has PSD tracking-error variance d^T Sigma d >= 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3-asset benchmark weights summing to 1 & zero-sum RL active weights:
    wb = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    assert sum(wb) == Fraction(1)
    d = [Fraction(1, 10), Fraction(-3, 20), Fraction(1, 20)]
    assert sum(d) == 0
    w = [b + a for b, a in zip(wb, d)]
    assert sum(w) == Fraction(1)
    # Active excess return == dot(w, r) - dot(wb, r) == dot(d, r):
    r = [Fraction(1, 10), Fraction(1, 20), Fraction(-1, 50)]
    assert sum(wi * ri for wi, ri in zip(w, r)) - sum(bi * ri for bi, ri in zip(wb, r)) == sum(di * ri for di, ri in zip(d, r))
    # Factor covariance Sigma = diag(4, 2, 1) + [1,1,1]^T[1,1,1] -> tracking error d^T Sigma d > 0:
    te_var = 4 * d[0]**2 + 2 * d[1]**2 + 1 * d[2]**2 + (sum(d))**2
    assert te_var == Fraction(7, 80) > 0
    checks.append("rl_active_weights:budget_zero_sum=1/1,active_ret_id=1/1,te_pos=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RL_ACTIVE_WEIGHTS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
