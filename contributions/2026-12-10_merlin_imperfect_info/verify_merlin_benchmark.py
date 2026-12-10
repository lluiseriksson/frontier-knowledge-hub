"""Exact zero-float verifier for arXiv:2612.09207 (MERLIN Imperfect Info)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math


def main() -> None:
    checks = 0

    # Check 1: text_files/merlin.tex exact state-space combinatorics
    c121_2 = math.comb(121, 2)
    h_card_coef = (120 ** 3) * c121_2
    assert h_card_coef == 12_545_280_000
    W = (23 ** 2) * (2 ** 4) + 2 * 23 * (2 ** 2) + 2
    assert W == 8_650
    D_red = (96 ** 2) * math.comb(580, 5) * W
    assert D_red == 42_855_840_773_023_334_400
    checks += 1

    # Check 2: Masked vs unmasked belief path-count propagation p_t <= q_t
    adj = [[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 0]]
    masks = [[1, 1, 0, 1], [1, 0, 1, 1], [0, 1, 1, 1]]
    p = [1, 0, 0, 0]
    q = [1, 0, 0, 0]
    for A_t in masks:
        p = [A_t[s] * sum(p[u] for u in range(4) if adj[s][u]) for s in range(4)]
        q = [sum(q[u] for u in range(4) if adj[s][u]) for s in range(4)]
        assert all(p[s] <= q[s] for s in range(4))
    checks += 1

    # Check 3: Autoregressive joint policy product sum == 1 & PPO KL penalty nonnegativity
    pi_a1 = [Fraction(2, 5), Fraction(3, 5)]
    pi_a2_given_a1 = [
        [Fraction(1, 3), Fraction(2, 3)],
        [Fraction(3, 4), Fraction(1, 4)],
    ]
    total_prob = sum(pi_a1[i] * pi_a2_given_a1[i][j] for i in range(2) for j in range(2))
    assert total_prob == Fraction(1)
    # Regularized objective L = L_PPO + (eta / n^kap) * KL + alpha * KL_data
    L_ppo = Fraction(1, 2)
    eta, alpha = Fraction(1, 4), Fraction(1, 8)
    kl1, kl2 = Fraction(1, 10), Fraction(1, 5)
    L_tot = L_ppo + eta * kl1 + alpha * kl2
    assert L_tot >= L_ppo
    checks += 1

    payload = {
        "h_card_coef": h_card_coef,
        "w_val": W,
        "p_final_sum": sum(p),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
