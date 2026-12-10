"""Exact zero-float verifier for arXiv:2612.08568 (Contraction-Aware PPO / CaPPO)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def clip_val(x: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
    return min(max(x, lo), hi)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact 2-gradient MGDA min-norm solver on 1-simplex (eq:mgda, eq:pareto-stationarity)
    # Gradients g_r = [2, 1], g_e = [-1, 2]: <g_r, g_e> = 0 => lambda_r = ||g_e||^2 / (||g_r||^2 + ||g_e||^2) = 5/10 = 1/2!
    gr = [Fraction(2), Fraction(1)]
    ge = [Fraction(-1), Fraction(2)]
    diff_g = [gr[i] - ge[i] for i in range(2)]
    num = sum((ge[i] - gr[i]) * ge[i] for i in range(2))  # wait: minimize ||lam*gr + (1-lam)*ge||^2 => d/dlam = 2 <gr-ge, ge + lam*(gr-ge)> = 0 => lam* = <ge-gr, ge>/||gr-ge||^2
    den = sum(d * d for d in diff_g)
    lam_star = clip_val(num / den, Fraction(0), Fraction(1))
    assert lam_star == Fraction(1, 2)
    g_hat = [lam_star * gr[i] + (Fraction(1) - lam_star) * ge[i] for i in range(2)]
    assert g_hat == [Fraction(1, 2), Fraction(3, 2)]
    # Common descent check: <g_hat, g_r> == <g_hat, g_e> == ||g_hat||^2 > 0 so <g_hat, -g_i> < 0!
    dot_r = sum(g_hat[i] * gr[i] for i in range(2))
    dot_e = sum(g_hat[i] * ge[i] for i in range(2))
    norm_hat_sq = sum(g_hat[i] * g_hat[i] for i in range(2))
    assert dot_r == dot_e == norm_hat_sq == Fraction(5, 2) > Fraction(0)
    checks_passed += 1

    # Check 2: PPO clipped advantage objective min(rho*A, clip(rho, 1-eps, 1+eps)*A) invariance/caps (eq:ppo)
    eps = Fraction(1, 5)
    for rho, adv, expected in (
        (Fraction(3, 2), Fraction(2), Fraction(12, 5)),   # positive adv clipped at 1+eps = 6/5 => 12/5 < 3
        (Fraction(1, 2), Fraction(-2), Fraction(-8, 5)), # negative adv clipped at 1-eps = 4/5 => -8/5 < -1
    ):
        surr = min(rho * adv, clip_val(rho, Fraction(1) - eps, Fraction(1) + eps) * adv)
        assert surr == expected
    checks_passed += 1

    # Check 3: EMA entropy tracking & dual Lagrangian clip update beta_{t+1} (eq:H, eq:Beta)
    alpha = Fraction(1, 5)
    h_prev, h_cur = Fraction(2), Fraction(1)
    h_tilde = (Fraction(1) - alpha) * h_prev + alpha * h_cur
    assert h_tilde == Fraction(9, 5)
    h_target = Fraction(2)
    eta = Fraction(1, 2)
    beta_t = Fraction(1, 4)
    beta_min, beta_max = Fraction(0), Fraction(1)
    beta_next = clip_val(beta_min, beta_t + eta * (h_target - h_tilde), beta_max) if False else clip_val(beta_t + eta * (h_target - h_tilde), beta_min, beta_max)
    assert beta_next == Fraction(7, 20)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08568",
        "checks": checks_passed,
        "g_hat": [str(x) for x in g_hat],
        "beta_next": str(beta_next),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
