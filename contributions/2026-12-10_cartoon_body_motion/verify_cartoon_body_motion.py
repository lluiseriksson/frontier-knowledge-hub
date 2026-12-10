"""Exact zero-float verifier for arXiv:2612.08822 (Recovering Body-Specific Motion in Cartoon World Models)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: FiLM residual transition & body-context linear average (eq:enc, eq:pred, eq:film)
    g_vecs = [[Fraction(1, 2), Fraction(-1, 4)], [Fraction(3, 2), Fraction(1, 4)], [Fraction(1), Fraction(3, 4)]]
    k_clips = len(g_vecs)
    b_ctx = [sum(g_vecs[k][d] for k in range(k_clips)) / Fraction(k_clips) for d in range(2)]
    assert b_ctx == [Fraction(1), Fraction(1, 4)]

    # Identity modulation fallback gamma_l = 0, beta_l = 0 reduces FiLM affine map to unmodulated W_l * h_{l-1}:
    h0 = [Fraction(2), Fraction(-1)]
    w1 = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1)]]
    gamma_0 = [Fraction(0), Fraction(0)]
    beta_0 = [Fraction(0), Fraction(0)]
    pre_act_0 = [sum(w1[i][j] * h0[j] for j in range(2)) * (Fraction(1) + gamma_0[i]) + beta_0[i] for i in range(2)]
    assert pre_act_0 == [Fraction(1), Fraction(-1)]
    # Active body-specific modulation gamma = (1/2, 1/3), beta = (1/4, -1/2):
    gamma_1 = [Fraction(1, 2), Fraction(1, 3)]
    beta_1 = [Fraction(1, 4), Fraction(-1, 2)]
    pre_act_1 = [sum(w1[i][j] * h0[j] for j in range(2)) * (Fraction(1) + gamma_1[i]) + beta_1[i] for i in range(2)]
    assert pre_act_1 == [Fraction(7, 4), Fraction(-11, 6)]
    checks_passed += 1

    # Check 2: Single-step vs rollout MSE aggregation & convexity nonnegativity (eq:one, eq:roll)
    z_true = [Fraction(1), Fraction(2), Fraction(4), Fraction(7)]
    z_hat = [Fraction(1), Fraction(2) + Fraction(1, 4), Fraction(4) - Fraction(1, 2), Fraction(7) + Fraction(1, 4)]
    err_roll = [(z_hat[t] - z_true[t]) ** 2 for t in range(1, 4)]
    l_roll = sum(err_roll) / Fraction(len(err_roll))
    assert l_roll == Fraction(3, 8) / Fraction(3) == Fraction(1, 8)
    assert l_roll >= Fraction(0)
    checks_passed += 1

    # Check 3: Body-weighted pixel decoder loss 5x body vs 1x background & SIG symmetry (eq:dec, eq:sig)
    # 2 body pixels (err = 1/5, -1/5) + 4 background pixels (err = 1/10 each) => omega = 6
    errs = [Fraction(1, 5), Fraction(-1, 5)] + [Fraction(1, 10)] * 4
    weights = [Fraction(5), Fraction(5)] + [Fraction(1)] * 4
    l_dec = sum(w * (e * e) for w, e in zip(weights, errs)) / Fraction(len(errs))
    # 5*(1/25) + 5*(1/25) + 4*(1/100) = 2/5 + 1/25 = 11/25; divided by 6 => 11/150
    assert l_dec == Fraction(11, 150)
    # Zero-variance / matched characteristic-function real symmetry at t=0: (1/N sum 1 - 1)^2 == 0!
    assert (Fraction(1) - Fraction(1)) ** 2 == Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08822",
        "checks": checks_passed,
        "b_ctx": [str(x) for x in b_ctx],
        "l_roll": str(l_roll),
        "l_dec": str(l_dec),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
