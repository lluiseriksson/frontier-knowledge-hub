"""Exact-Q verifier for arXiv:2612.11064 (leave-diagonal-out gradient norm U-statistic estimator)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_noise_cut(grads: list[tuple[Fraction, Fraction]]) -> dict[str, str]:
    k = len(grads)
    assert k >= 2
    sum_vec = (sum(g[0] for g in grads), sum(g[1] for g in grads))
    sum_sq_norm = sum_vec[0] ** 2 + sum_vec[1] ** 2
    indiv_sq_sum = sum(g[0] ** 2 + g[1] ** 2 for g in grads)
    cross_sum = sum(
        grads[b][0] * grads[c][0] + grads[b][1] * grads[c][1]
        for b in range(k)
        for c in range(k)
        if b != c
    )
    assert cross_sum == sum_sq_norm - indiv_sq_sum
    u_est = cross_sum / (k * (k - 1))
    # Mean vector norm identity ||(1/K) sum g_b||^2 = (sum ||g_b||^2 + cross_sum)/K^2
    mean_sq = (sum_vec[0] / k) ** 2 + (sum_vec[1] / k) ** 2
    assert mean_sq == (indiv_sq_sum + cross_sum) / (k * k)
    return {"u_est": str(u_est), "mean_sq": str(mean_sq), "bias_gap": str(mean_sq - u_est)}


def main() -> None:
    cases = [
        [(Fraction(1, 1), Fraction(0, 1)), (Fraction(1, 1), Fraction(1, 1)), (Fraction(1, 1), Fraction(-1, 1))],
        [(Fraction(3, 2), Fraction(1, 2)), (Fraction(1, 2), Fraction(-1, 2)), (Fraction(1, 1), Fraction(0, 1))],
        [(Fraction(2, 1), Fraction(1, 3)), (Fraction(2, 1), Fraction(1, 3))],
    ]
    out = [check_noise_cut(c) for c in cases]
    assert out[0]["u_est"] == "2/3" and out[0]["mean_sq"] == "1"
    assert out[2]["u_est"] == out[2]["mean_sq"]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
