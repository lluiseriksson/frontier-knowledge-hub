"""Exact rational verifier for Stochastic AdamW second-moment domination, discrete bias correction, and noise-norm bounds (arXiv:2612.09576)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def bias_correction_factors(steps: list[tuple[Fraction, Fraction, Fraction]]) -> tuple[list[Fraction], list[Fraction], list[Fraction]]:
    """Compute exact eq:discrete-correction-factors and eq:variable-memory-rates: (t_n, A_n, B_n)."""
    t_vals: list[Fraction] = [Fraction(0)]
    a_corr: list[Fraction] = [Fraction(0)]
    b_corr: list[Fraction] = [Fraction(0)]
    prod_alpha = Fraction(1)
    prod_beta = Fraction(1)
    for h_j, a_j, b_j in steps:
        alpha_j = Fraction(1) - h_j * a_j
        beta_j = Fraction(1) - h_j * b_j
        assert Fraction(0) <= alpha_j <= Fraction(1)
        assert Fraction(0) <= beta_j <= Fraction(1)
        prod_alpha *= alpha_j
        prod_beta *= beta_j
        t_vals.append(t_vals[-1] + h_j)
        a_corr.append(Fraction(1) - prod_alpha)
        b_corr.append(Fraction(1) - prod_beta)
    return t_vals, a_corr, b_corr


def main() -> None:
    checks = 0

    # Check 1: eq:moment-domination S_i(x) = (d_i F)^2 + Var(g_i) >= (d_i F)^2 across rational discrete mini-batches
    probs = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)]
    assert sum(probs) == 1
    grads = [
        [Fraction(-3, 2), Fraction(2, 5)],
        [Fraction(1, 4), Fraction(7, 5)],
        [Fraction(3, 4), Fraction(2, 5)],
    ]
    for coord in (0, 1):
        mean_g = sum(p * g[coord] for p, g in zip(probs, grads))
        second_moment = sum(p * g[coord] * g[coord] for p, g in zip(probs, grads))
        var_g = sum(p * ((g[coord] - mean_g) ** 2) for p, g in zip(probs, grads))
        assert second_moment == mean_g * mean_g + var_g
        assert second_moment >= mean_g * mean_g
        assert var_g >= 0
    checks += 1

    # Check 2: eq:discrete-correction-factors & eq:variable-memory-rates monotonicity and step recurrence
    steps = [
        (Fraction(1, 10), Fraction(1), Fraction(1, 10)),
        (Fraction(1, 10), Fraction(6, 5), Fraction(3, 20)),
        (Fraction(1, 15), Fraction(9, 10), Fraction(1, 8)),
        (Fraction(1, 20), Fraction(1), Fraction(1, 10)),
    ]
    t_vals, a_corr, b_corr = bias_correction_factors(steps)
    for idx in range(len(steps)):
        h_j, a_j, b_j = steps[idx]
        # Exact recurrence A_{n+1} - A_n == h_{n+1} * a_{n+1} * (1 - A_n)
        assert a_corr[idx + 1] - a_corr[idx] == h_j * a_j * (Fraction(1) - a_corr[idx])
        assert b_corr[idx + 1] - b_corr[idx] == h_j * b_j * (Fraction(1) - b_corr[idx])
        assert Fraction(0) <= a_corr[idx] <= a_corr[idx + 1] <= Fraction(1)
        assert Fraction(0) <= b_corr[idx] <= b_corr[idx + 1] <= Fraction(1)
    # Time grid refinement check
    assert t_vals[-1] == sum(s[0] for s in steps)
    checks += 1

    # Check 3: lem:noise-norm-remainder at p=2 and adaptive step remainder control
    u = [Fraction(3, 4), Fraction(-1, 2), Fraction(2, 3)]
    w = [Fraction(1, 5), Fraction(3, 10), Fraction(-2, 5)]
    u_sq = sum(x * x for x in u)
    w_sq = sum(y * y for y in w)
    uw = sum(x * y for x, y in zip(u, w))
    sum_sq = sum((x + y) ** 2 for x, y in zip(u, w))
    assert sum_sq == u_sq + 2 * uw + w_sq
    for c_p in [Fraction(1), Fraction(3, 2), Fraction(2)]:
        assert sum_sq <= u_sq + 2 * uw + c_p * w_sq
    # Also verify exact algebraic grid deviation metric d_eta
    a_tar, b_tar = Fraction(1), Fraction(1, 10)
    d_eta = max(abs(a_j - a_tar) + abs(b_j - b_tar) for _, a_j, b_j in steps)
    assert d_eta == Fraction(1, 4)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09576",
        "checks": checks,
        "A_final": str(a_corr[-1]),
        "B_final": str(b_corr[-1]),
        "d_eta": str(d_eta),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
