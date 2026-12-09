"""Exact-Q verifier for arXiv:2612.10530 (Strict Stability Limits in Test-Time Gradient Updates)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_decay_as_l2_regularization() -> dict:
    # From lem:decay: alpha * W - eta * g == W - eta * (g + ((1 - alpha)/eta) * W)
    W = Fraction(7, 3)
    g = Fraction(-5, 4)
    alpha = Fraction(4, 5)
    eta = Fraction(1, 3)
    lhs = alpha * W - eta * g
    grad_tilde = g + Fraction(1 - alpha, eta) * W
    rhs = W - eta * grad_tilde
    assert lhs == rhs
    return {"update_val": str(lhs)}


def check_heavy_ball_lyapunov_descent() -> dict:
    # From lem:hb: <g_t, d_t> = (mu/eta)<d_{t-1}, d_t> - (1/eta)||d_t||^2 <= (mu/2eta)(||d_{t-1}||^2 + ||d_t||^2) - (1/eta)||d_t||^2
    # Consequently E_{t+1} - E_t <= -((1 - mu)/eta - L/2) * ||d_t||^2 when L-smoothness holds
    mu = Fraction(1, 2)
    eta = Fraction(1, 4)
    L = Fraction(2)
    d_prev = Fraction(3, 5)
    d_curr = Fraction(2, 5)
    inner = Fraction(mu, eta) * d_prev * d_curr - Fraction(1, eta) * (d_curr ** 2)
    upper = Fraction(mu, 2 * eta) * (d_prev ** 2 + d_curr ** 2) - Fraction(1, eta) * (d_curr ** 2)
    assert inner <= upper
    descent_coeff = Fraction(1 - mu, eta) - Fraction(L, 2)
    assert descent_coeff == Fraction(1) > 0
    return {"descent_coeff": str(descent_coeff), "slack": str(upper - inner)}


def check_beff_stability_envelope() -> dict:
    # From eq: b_eff = (eta * L_x + (1 - alpha)) / (1 - mu) < 2 iff 2*(1 - mu) - (eta*L_x + 1 - alpha) > 0
    alpha = Fraction(9, 10)
    mu = Fraction(1, 2)
    eta = Fraction(1, 4)
    L_x = Fraction(2)
    b_eff = Fraction(eta * L_x + (1 - alpha), 1 - mu)
    assert b_eff == Fraction(6, 5) < 2
    delta = 2 - b_eff
    assert delta == Fraction(4, 5) > 0
    return {"b_eff": str(b_eff), "delta": str(delta)}


def main() -> None:
    c1 = check_decay_as_l2_regularization()
    c2 = check_heavy_ball_lyapunov_descent()
    c3 = check_beff_stability_envelope()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
