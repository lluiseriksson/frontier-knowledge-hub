"""Exact rational verifier for Bayesian log-likelihood reputation updates, martingale invariance E[phi']=phi, repeated discounted payoffs, and action-frequency subdivision scaling (arXiv:2612.09487)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # Check 1: gl_n log-odds multiplicative Bayes updating, martingale property E[phi'] = phi, variance reduction
    phi0 = Fraction(2, 5)
    # Two binary signal realizations (g, b) with commitment type probs (p_g, p_b) and normal type (q_g, q_b):
    p_g, p_b = Fraction(3, 4), Fraction(1, 4)
    q_g, q_b = Fraction(1, 3), Fraction(2, 3)
    P_sig_g = phi0 * p_g + (1 - phi0) * q_g
    P_sig_b = phi0 * p_b + (1 - phi0) * q_b
    assert P_sig_g + P_sig_b == 1
    phi_g = (phi0 * p_g) / P_sig_g
    phi_b = (phi0 * p_b) / P_sig_b
    # Multiplicative odds updates:
    odds0 = phi0 / (1 - phi0)
    assert (phi_g / (1 - phi_g)) == odds0 * (p_g / q_g)
    assert (phi_b / (1 - phi_b)) == odds0 * (p_b / q_b)
    # Exact Bayes martingale: E[phi'] == phi0:
    assert P_sig_g * phi_g + P_sig_b * phi_b == phi0
    # Strict posterior uncertainty reduction E[phi'*(1-phi')] < phi0*(1-phi0):
    unc0 = phi0 * (1 - phi0)
    unc_post = P_sig_g * phi_g * (1 - phi_g) + P_sig_b * phi_b * (1 - phi_b)
    assert unc_post < unc0
    checks += 1

    # Check 2: Discounted average payoff normalization (1-delta) sum delta^k u_k & one-shot deviation incentive
    for delta in (Fraction(4, 5), Fraction(9, 10), Fraction(19, 20)):
        u0 = Fraction(7, 3)
        T = 6
        partial = (1 - delta) * sum((delta ** k) * u0 for k in range(T)) + (delta ** T) * u0
        assert partial == u0
        # One-shot deviation bound: (1-delta)*(u_dev - u_coop) <= delta*(V_coop - V_punish)
        u_coop, u_dev = Fraction(2), Fraction(5, 2)
        V_coop, V_pun = Fraction(2), Fraction(-2)
        if delta >= Fraction(1, 9):
            assert (1 - delta) * (u_dev - u_coop) <= delta * (V_coop - V_pun)
    checks += 1

    # Check 3: eq:signal & eq:brownian frequent-action diffusion scaling invariance
    # Splitting interval Delta into m sub-steps of length Delta/m preserves mean sum(mu * Delta/m) == mu*Delta
    # and variance sum(s^2 * Delta/m) == s^2 * Delta as m -> infinity!
    mu_drift = Fraction(3, 2)
    s_vol = Fraction(2, 3)
    Delta = Fraction(1, 2)
    for m in (4, 16, 64):
        agg_mean = sum(mu_drift * (Delta / m) for _ in range(m))
        agg_var = sum((s_vol ** 2) * (Delta / m) for _ in range(m))
        assert agg_mean == mu_drift * Delta
        assert agg_var == (s_vol ** 2) * Delta
        # Signal-to-noise ratio (mu / s)^2 * Delta is frequency-invariant:
        assert (agg_mean ** 2) / agg_var == (mu_drift ** 2) * Delta / (s_vol ** 2)
    checks += 1

    payload = {
        "phi_g": str(phi_g),
        "phi_b": str(phi_b),
        "unc_post": str(unc_post),
        "snr_delta": str((mu_drift ** 2) * Delta / (s_vol ** 2)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
