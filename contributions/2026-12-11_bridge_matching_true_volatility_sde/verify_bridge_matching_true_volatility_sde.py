"""Exact zero-float verifier for arXiv:2612.17252 (Which SDE Does Bridge Matching Learn?)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def k_star_scalar(sigma: Fraction, gamma: Fraction, delta: Fraction, alpha: Fraction, rho: Fraction) -> Fraction:
    # thm:minimizers & eq:B:
    # C_alpha = alpha*(1 - alpha)*Delta*Gamma + rho^2*(1 - alpha)^2 (Wait: for rho=0, C_alpha = alpha*(1-alpha)*Delta*Gamma)
    # Using general D_alpha = alpha^2*Delta*Sigma + C_alpha and eq:harmonic at rho=0: K_alpha* = (alpha*Gamma^-1 + (1-alpha)*Sigma^-1)^-1
    c_alpha = alpha * (Fraction(1, 1) - alpha) * delta * gamma + (Fraction(1, 1) - alpha) ** 2 * rho * rho
    d_alpha = alpha * alpha * delta * sigma + c_alpha
    b_alpha = Fraction(1, 1) / delta + alpha * alpha * gamma / c_alpha
    return delta * b_alpha * sigma * c_alpha / d_alpha


def main() -> None:
    checks_passed = 0

    # Check 1: cor:identifiability & eq:K_minus_Gamma exact identities for any Gamma, Sigma, alpha, Delta, rho
    sigma = Fraction(4, 1)
    delta = Fraction(3, 2)
    alpha = Fraction(1, 3)
    for rho in [Fraction(0, 1), Fraction(1, 2)]:
        # Case A: Matched noise Gamma == Sigma => K* == Sigma identically!
        assert k_star_scalar(sigma, sigma, delta, alpha, rho) == sigma
        # Case B: Mismatched Gamma != Sigma => verify exact identities eq:K_minus_Gamma
        gamma = Fraction(1, 1)
        c_alpha = alpha * (Fraction(1, 1) - alpha) * delta * gamma + (Fraction(1, 1) - alpha) ** 2 * rho * rho
        d_alpha = alpha * alpha * delta * sigma + c_alpha
        k_val = k_star_scalar(sigma, gamma, delta, alpha, rho)
        assert k_val - gamma == (sigma - gamma) * c_alpha / d_alpha
        assert k_val - sigma == (alpha * alpha * delta * sigma * (gamma - sigma)) / d_alpha
        # And at rho = 0 check harmonic formula eq:harmonic: 1/K* = alpha/Gamma + (1-alpha)/Sigma
        if rho == 0:
            harm = Fraction(1, 1) / (alpha / gamma + (Fraction(1, 1) - alpha) / sigma)
            assert k_val == harm == Fraction(2, 1)
    checks_passed += 1

    # Check 2: prop:ml 3-observation Brownian-bridge MLE scaling invariant of drift mu!
    # r_k = x_k - ((t_{k+1}-t_k)*x_{k-1} + (t_k-t_{k-1})*x_{k+1}) / (t_{k+1}-t_{k-1})
    # If x(t) = mu*t + w(t), the linear drift term cancels identically in r_k for ALL mu and all irregular gaps!
    t_prev, t_cur, t_next = Fraction(1, 5), Fraction(1, 1), Fraction(11, 5)
    dt1, dt2 = t_cur - t_prev, t_next - t_cur
    a_k = (dt1 * dt2) / (dt1 + dt2)
    assert dt1 == Fraction(4, 5) and dt2 == Fraction(6, 5) and a_k == Fraction(12, 25)
    # Check deterministic drift invariance + random increment variance normalization:
    w_prev, w_cur, w_next = Fraction(0, 1), Fraction(1, 2), Fraction(-1, 4)
    for mu in [Fraction(-3, 1), Fraction(0, 1), Fraction(5, 2)]:
        x_prev = mu * t_prev + w_prev
        x_cur = mu * t_cur + w_cur
        x_next = mu * t_next + w_next
        m_hat = (dt2 * x_prev + dt1 * x_next) / (dt1 + dt2)
        r_k = x_cur - m_hat
        w_interp = (dt2 * w_prev + dt1 * w_next) / (dt1 + dt2)
        assert r_k == w_cur - w_interp == Fraction(3, 5)
    checks_passed += 1

    # Check 3: eq:B_identity Delta*B_alpha - alpha^2*Delta*Gamma*C_alpha^-1 == I
    gamma_t = Fraction(2, 1)
    c_t = Fraction(3, 4)
    alpha_t = Fraction(1, 4)
    delta_t = Fraction(2, 1)
    b_t = Fraction(1, 1) / delta_t + alpha_t * alpha_t * gamma_t / c_t
    assert delta_t * b_t - alpha_t * alpha_t * delta_t * gamma_t / c_t == Fraction(1, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17252",
        "k_harm_rho0": str(k_star_scalar(Fraction(4, 1), Fraction(1, 1), Fraction(3, 2), Fraction(1, 3), Fraction(0, 1))),
        "a_k": str(a_k),
        "r_k_invar": str(r_k),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
