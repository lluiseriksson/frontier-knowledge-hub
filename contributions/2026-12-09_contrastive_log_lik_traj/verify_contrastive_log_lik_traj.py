"""Exact-Q verifier for arXiv:2612.10386 (Contrastive Likelihood Trajectories & Linear Position Weights)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_log_likelihood_telescoping() -> dict:
    # From eq:sequence_prompt_ratio: sum_{t=1}^T (log p+(t) - log p-(t)) == log P+(x) - log P-(x)
    lp_pos = [Fraction(-1, 2), Fraction(-3, 4), Fraction(-1, 3), Fraction(-2, 5)]
    lp_neg = [Fraction(-1), Fraction(-5, 4), Fraction(-2, 3), Fraction(-1, 2)]
    ells = [a - b for a, b in zip(lp_pos, lp_neg)]
    assert sum(ells) == sum(lp_pos) - sum(lp_neg) == Fraction(43, 30)
    # RLPD clipped excess d_t = max(0, ell_t) >= 0 satisfies sum d_t >= sum ell_t
    ds = [max(Fraction(0), e) for e in ells]
    assert all(d >= 0 for d in ds) and sum(ds) >= sum(ells)
    return {"sum_ell": str(sum(ells)), "sum_d": str(sum(ds))}


def check_linear_position_weighted_score() -> dict:
    # From eq:linear_weights: C_linear = (sum_{t=1}^T t * d_t) / (sum_{t=1}^T t)
    # Verify exact normalization sum_{t=1}^T t = T*(T+1)/2 and convex envelope min(d) <= C_linear <= max(d)!
    T = 5
    ds = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(3, 2)]
    denom = T * (T + 1) // 2
    assert denom == 15
    c_lin = Fraction(sum((t + 1) * ds[t] for t in range(T)), denom)
    assert min(ds) <= c_lin <= max(ds) and c_lin == Fraction(1, 1)
    return {"c_lin": str(c_lin), "weight_sum": denom}


def check_hinge_separation_loss_nonneg() -> dict:
    # From eq: L_sep = max(0, delta - (C_ai - C_hu)) >= 0
    delta = Fraction(1, 2)
    cases = [(Fraction(3, 4), Fraction(1, 8)), (Fraction(2, 5), Fraction(1, 5))]
    losses = [max(Fraction(0), delta - (c_ai - c_hu)) for c_ai, c_hu in cases]
    assert losses == [Fraction(0), Fraction(3, 10)] and all(l >= 0 for l in losses)
    return {"loss_close": str(losses[1])}


def main() -> None:
    c1 = check_log_likelihood_telescoping()
    c2 = check_linear_position_weighted_score()
    c3 = check_hinge_separation_loss_nonneg()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
