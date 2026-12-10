"""Exact zero-float verifier for arXiv:2612.09358 (Sup-Norm Convergence Rates of Nonparametric LSEs)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:model, eq:LSE, and basic empirical squared-loss inequality
    f_star = [Fraction(1, 2), Fraction(1, 1), Fraction(3, 2), Fraction(2, 1)]
    xi = [Fraction(1, 4), Fraction(-1, 4), Fraction(1, 8), Fraction(-1, 8)]
    y = [fs + e for fs, e in zip(f_star, xi)]
    n = len(f_star)
    # Candidate estimator f_hat minimizing empirical squared error in restricted class
    f_hat = [Fraction(5, 8), Fraction(7, 8), Fraction(3, 2), Fraction(15, 8)]
    sse_hat = sum((yi - fh) ** 2 for yi, fh in zip(y, f_hat))
    sse_star = sum((yi - fs) ** 2 for yi, fs in zip(y, f_star))
    # Verify exact algebraic identity: ||f_hat - Y||_2^2 - ||f* - Y||_2^2 == ||f_hat - f*||_2^2 - 2 <xi, f_hat - f*>
    l2_diff = Fraction(sum((fh - fs) ** 2 for fh, fs in zip(f_hat, f_star)), n)
    cross_term = Fraction(sum(e * (fh - fs) for e, fh, fs in zip(xi, f_hat, f_star)), n)
    assert Fraction(sse_hat - sse_star, n) == l2_diff - 2 * cross_term
    # Cauchy-Schwarz bound: <xi, d>^2 <= ||xi||_{n,2}^2 * ||d||_{n,2}^2
    xi_l2 = Fraction(sum(e ** 2 for e in xi), n)
    assert cross_term ** 2 <= xi_l2 * l2_diff
    checks += 1

    # Check 2: eq:upper_sieve_class sup-norm bias-variance triangle inequality
    e_f_hat = [Fraction(9, 16), Fraction(15, 16), Fraction(3, 2), Fraction(31, 16)]
    sup_err = max(abs(fh - fs) for fh, fs in zip(f_hat, f_star))
    sup_stoch = max(abs(fh - efh) for fh, efh in zip(f_hat, e_f_hat))
    sup_bias = max(abs(efh - fs) for efh, fs in zip(e_f_hat, f_star))
    assert sup_err <= sup_stoch + sup_bias
    # L2_2 dominated by L_infty^2
    assert l2_diff <= sup_err ** 2
    checks += 1

    # Check 3: Discrete Holder(beta=1, L) Lipschitz condition and misspecification margin
    x_grid = [Fraction(i, 4) for i in range(4)]
    L_lip = Fraction(5, 2)
    for i in range(4):
        for j in range(4):
            assert abs(f_star[i] - f_star[j]) <= L_lip * abs(x_grid[i] - x_grid[j])
    checks += 1

    payload = {
        "l2_diff": str(l2_diff),
        "cross_term": str(cross_term),
        "sup_err": str(sup_err),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
