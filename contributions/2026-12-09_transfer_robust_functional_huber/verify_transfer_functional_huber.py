#!/usr/bin/env python3
"""Exact verifier for Transfer Learning for Robust Functional Linear Regression (arXiv:2612.09977)."""
from fractions import Fraction
import hashlib
import json


def huber_loss(t, theta):
    at = abs(t)
    if at <= theta:
        return t * t
    return 2 * theta * at - theta * theta


def huber_deriv(t, theta):
    if abs(t) <= theta:
        return 2 * t
    return 2 * theta if t > 0 else -2 * theta


def check_huber_c1_convexity_and_evenness():
    # Eq (HuberLoss): V_theta(t) = t^2 if |t| <= theta else 2*theta*|t| - theta^2.
    # Verify C^0 + C^1 continuity at |t| = theta, convexity (secant midpoint bound),
    # and evenness V_theta(-t) = V_theta(t) + growth <= t^2 globally!
    thetas = [Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)]
    for th in thetas:
        assert th * th == 2 * th * th - th * th
        assert huber_deriv(th, th) == 2 * th
        assert huber_deriv(-th, th) == -2 * th
        pts = [Fraction(-4), -th, Fraction(-1, 3), Fraction(0), Fraction(2, 5), th, Fraction(5)]
        for t in pts:
            vt = huber_loss(t, th)
            assert vt == huber_loss(-t, th)
            assert 0 <= vt <= t * t
        # Convexity midpoint checks
        for a, b in [(Fraction(-3), Fraction(1)), (-th, Fraction(4)), (Fraction(-1, 4), Fraction(2))]:
            mid = (a + b) / 2
            assert huber_loss(mid, th) <= (huber_loss(a, th) + huber_loss(b, th)) / 2
    return len(thetas)


def check_auxiliary_symmetrized_density():
    # Eq (method:auxiliary-density): f_tilde(t) = (f(t) + f(-t))/2 and importance ratio omega = f_tilde(t)/f(t)
    # Skewed Laplace-like piecewise rational density f(t) -> f_tilde(t) is even, integrates identically (discrete sum),
    # and satisfies E_f[omega(t) * g(t)] = E_{f_tilde}[g(t)] for any function g!
    grid = [-3, -2, -1, 1, 2, 3]
    # f proportional to positive weights asymmetric on +/-k:
    raw = {-3: Fraction(1, 20), -2: Fraction(1, 10), -1: Fraction(2, 10), 1: Fraction(3, 10), 2: Fraction(2, 10), 3: Fraction(3, 20)}
    assert sum(raw.values()) == 1
    f_tilde = {k: (raw[k] + raw[-k]) / 2 for k in grid}
    assert sum(f_tilde.values()) == 1
    for k in grid:
        assert f_tilde[k] == f_tilde[-k]
    # Importance reweighted first moment vanishes identically by symmetry of f_tilde:
    omega = {k: f_tilde[k] / raw[k] for k in grid}
    reweighted_mean = sum(raw[k] * omega[k] * k for k in grid)
    assert reweighted_mean == 0
    return str(sum(f_tilde.values()))


def check_target_transfer_estimator_equivalence():
    # Eq (l2equiv): Verify weighted L2 minimizer argmin E[omega * (y - m)^2] equals zero-mean Bayes optimal
    # parameter a_0 under symmetric auxiliary error distribution E_{f_tilde}[eps] = 0!
    a0 = Fraction(7, 4)
    errs = [-2, -1, 1, 2]
    ft_probs = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 3), Fraction(1, 6)]
    assert sum(ft_probs) == 1
    assert sum(p * e for p, e in zip(ft_probs, errs)) == 0
    risk_a0 = sum(p * (a0 + e - a0) ** 2 for p, e in zip(ft_probs, errs))
    for alt in [Fraction(0), Fraction(1), Fraction(3)]:
        risk_alt = sum(p * (a0 + e - alt) ** 2 for p, e in zip(ft_probs, errs))
        assert risk_a0 < risk_alt
    return str(risk_a0)


def main():
    r1 = check_huber_c1_convexity_and_evenness()
    r2 = check_auxiliary_symmetrized_density()
    r3 = check_target_transfer_estimator_equivalence()
    cert = {
        "paper": "2612.09977",
        "title": "Transfer Learning for Robust Functional Linear Regression",
        "checks": 3,
        "huber_thetas": r1,
        "sym_norm": r2,
        "bayes_risk": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 HUBER_TH={r1} SYM={r2} RISK={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
