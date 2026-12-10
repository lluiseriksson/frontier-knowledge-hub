"""Exact rational verifier for BO-VLA behavior routing & load-balancing (arXiv:2612.09814)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def lora_expert_params(num_experts: int, rank: int, proj_dims: list[tuple[int, int]]) -> int:
    """Exact parameter count P_experts = N * rho * sum_j (d_in_j + d_out_j) (eq:app-expert-count)."""
    return num_experts * rank * sum(d_in + d_out for d_in, d_out in proj_dims)


def load_balance_loss(num_experts: int, frac_f: list[Fraction], prob_p: list[Fraction]) -> Fraction:
    """Exact auxiliary load-balancing loss L_bal = N * sum_{e=1}^N F_e * P_e (eq:app-balance)."""
    return Fraction(num_experts) * sum(f_e * p_e for f_e, p_e in zip(frac_f, prob_p))


def clipped_grad_scale(norm_pat: Fraction, norm_bal: Fraction, eps: Fraction) -> Fraction:
    """Gradient clipping gain alpha = min(1, (1/20) * ||g_pat|| / max(||g_bal||, eps)) (eq:app-aux)."""
    denom = max(norm_bal, eps)
    ratio = Fraction(1, 20) * norm_pat / denom
    return min(Fraction(1), ratio)


def main() -> None:
    checks = 0

    # Check 1: Exact LoRA behavior-expert parameter scaling vs full low-rank per-task allocation
    proj = [(768, 768), (768, 3072), (3072, 768)]
    p_8_16 = lora_expert_params(8, 16, proj)
    p_4_16 = lora_expert_params(4, 16, proj)
    assert p_8_16 == 8 * 16 * (1536 + 3840 + 3840) == 1_179_648
    assert p_8_16 == 2 * p_4_16
    # Dense full-rank alternative: sum(d_in * d_out) * N >> P_experts
    dense_n = 8 * sum(a * b for a, b in proj)
    assert dense_n == 42_467_328 and p_8_16 * 36 == dense_n
    checks += 1

    # Check 2: Load-balancing Cauchy-Schwarz lower bound at uniform routing F_e = P_e = 1/N
    n_exp = 4
    uniform = [Fraction(1, n_exp)] * n_exp
    l_unif = load_balance_loss(n_exp, uniform, uniform)
    assert l_unif == Fraction(1)
    # Non-uniform distribution with sum F_e = sum P_e = 1 and F = P yields exact Lagrange sum-of-squares >= 1
    skewed = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)]
    assert sum(skewed) == Fraction(1)
    l_skew = load_balance_loss(n_exp, skewed, skewed)
    lagrange_diff = sum(
        (skewed[i] - skewed[j]) ** 2
        for i in range(n_exp)
        for j in range(i + 1, n_exp)
    )
    assert n_exp * l_skew - n_exp * Fraction(1) == n_exp * lagrange_diff
    assert l_skew == Fraction(11, 8) and l_skew > l_unif
    checks += 1

    # Check 3: Auxiliary gradient clipping guarantee alpha * ||g_bal|| <= (1/20) * ||g_pat||
    eps = Fraction(1, 10**12)
    for npat, nbal in ((Fraction(4), Fraction(10)), (Fraction(100), Fraction(1)), (Fraction(2), eps)):
        alpha = clipped_grad_scale(npat, nbal, eps)
        assert alpha * nbal <= Fraction(1, 20) * npat
        assert Fraction(0) < alpha <= Fraction(1)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09814",
        "checks": checks,
        "p_8_16": p_8_16,
        "l_unif": str(l_unif),
        "l_skew": str(l_skew),
        "ratio_dense": dense_n // p_8_16,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
