"""Exact rational verifier for CMoE coarse-grained structured sparsity (arXiv:2612.09817)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def active_fraction(k: int, total_experts: int) -> Fraction:
    """Compute and weight-movement active fraction k / E."""
    return Fraction(k, total_experts)


def saved_fraction(k: int, total_experts: int) -> Fraction:
    """Saved compute and weight-movement fraction (E - k) / E = 1 - k / E."""
    return Fraction(total_experts - k, total_experts)


def cmoe_ffn_params(d_model: int, d_ff: int, active_k: int, total_experts: int) -> int:
    """Exact active FFN parameters across 3 matrices (gate, up, down) for k of E experts."""
    expert_cols = d_ff // total_experts
    return 3 * active_k * d_model * expert_cols


def persist_logit(g_val: Fraction, is_cached: bool, alpha: Fraction) -> Fraction:
    """Temporal routing persistence logit tilde_g = g + alpha * 1_{i in S_{t-1}} (eq:logit-bias)."""
    return g_val + (alpha if is_cached else Fraction(0))


def main() -> None:
    checks = 0

    # Check 1: Partition exactness and compute/movement fraction complement across expert counts
    for total_e in (8, 16, 32, 64):
        for k in (1, 2, 4, total_e // 2):
            act = active_fraction(k, total_e)
            sav = saved_fraction(k, total_e)
            assert act + sav == Fraction(1)
            assert act > Fraction(0) and sav >= Fraction(0)
    # Concrete LLM slice d=4096, d_ff=14336 (divisible by E=16): dense = 3 * 4096 * 14336, k=4 gives 1/4
    d_model, d_ff, total_e, active_k = 4096, 14336, 16, 4
    assert d_ff % total_e == 0
    dense_params = 3 * d_model * d_ff
    act_params = cmoe_ffn_params(d_model, d_ff, active_k, total_e)
    assert Fraction(act_params, dense_params) == Fraction(active_k, total_e) == Fraction(1, 4)
    checks += 1

    # Check 2: Exact normalized router combination weights sum to 1 (eq:combine)
    # Rational surrogate scores w_i > 0 -> pi_i = w_i / sum_{j in S} w_j
    weights = [Fraction(3, 2), Fraction(7, 4), Fraction(5, 8), Fraction(9, 8)]
    total_w = sum(weights)
    pis = [w / total_w for w in weights]
    assert sum(pis) == Fraction(1)
    assert all(Fraction(0) < p < Fraction(1) for p in pis)
    checks += 1

    # Check 3: Logit bias monotonicity & hysteresis margin preservation (eq:logit-bias)
    alpha = Fraction(1, 4)
    g_cached = Fraction(5, 8)
    g_fresh = Fraction(3, 4)
    # Cached trailing gap g_fresh - g_cached = 1/8 < alpha = 1/4 gets flipped cleanly to favor cached expert
    t_cached = persist_logit(g_cached, True, alpha)
    t_fresh = persist_logit(g_fresh, False, alpha)
    assert t_cached == Fraction(7, 8) and t_fresh == Fraction(3, 4)
    assert t_cached > t_fresh
    # Order preservation among two cached experts
    assert persist_logit(Fraction(9, 8), True, alpha) > t_cached
    checks += 1

    payload = {
        "paper": "arXiv:2612.09817",
        "checks": checks,
        "act_params_4_16": act_params,
        "dense_params": dense_params,
        "sum_w": str(total_w),
        "t_cached": str(t_cached),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
