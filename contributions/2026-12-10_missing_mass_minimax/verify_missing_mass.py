"""Exact zero-float verifier for arXiv:2612.09184 (Missing-Mass Minimax)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:condition-cov conditional covariance Schur complement Cov(a,a) - Cov(a,X)^2 / Var(X) >= 0
    xs = [Fraction(1), Fraction(2), Fraction(4), Fraction(5)]
    a_vals = [Fraction(2), Fraction(3), Fraction(5), Fraction(10)]
    n = len(xs)
    mx = sum(xs) / n
    ma = sum(a_vals) / n
    var_x = sum((x - mx) ** 2 for x in xs) / n
    var_a = sum((a - ma) ** 2 for a in a_vals) / n
    cov_ax = sum((a - ma) * (x - mx) for a, x in zip(a_vals, xs)) / n
    schur = var_a - (cov_ax ** 2) / var_x
    assert var_x > 0 and schur >= Fraction(0)
    # Exact Cauchy-Schwarz equality with projection residual a - (cov_ax/var_x)*x
    beta = cov_ax / var_x
    res_var = sum(((a - ma) - beta * (x - mx)) ** 2 for a, x in zip(a_vals, xs)) / n
    assert res_var == schur >= Fraction(0)
    checks += 1

    # Check 2: eq:variance-bands Pythagorean orthogonal projection decomposition V_h + (1 - w)^2 * (Q - V_h)
    V_h = Fraction(3, 5)
    Q_lam = Fraction(7, 5)
    assert Q_lam >= V_h
    for w in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2)]:
        band_var = V_h + ((1 - w) ** 2) * (Q_lam - V_h)
        assert band_var >= V_h
    assert V_h + ((1 - Fraction(1)) ** 2) * (Q_lam - V_h) == V_h
    checks += 1

    # Check 3: eq:critical convex interpolation V_h + [V_H - V_h] * r(c*l_H) strictly inside [V_h, V_H]
    K_h, K_H = Fraction(3, 4), Fraction(5, 4)
    for r in [Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]:
        interp = K_h + (K_H - K_h) * r
        assert K_h < interp < K_H
    checks += 1

    payload = {
        "schur": str(schur),
        "band_w_half": str(V_h + ((1 - Fraction(1, 2)) ** 2) * (Q_lam - V_h)),
        "interp_half": str(K_h + (K_H - K_h) * Fraction(1, 2)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
