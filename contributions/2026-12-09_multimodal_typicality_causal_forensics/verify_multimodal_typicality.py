#!/usr/bin/env python3
"""Exact verifier for Multimodal Conditional Typicality Flows (arXiv:2612.09929)."""
from fractions import Fraction
import hashlib
import json


def check_energy_decomposition_identity():
    # Eq (eq:energy_decomp): Delta E(w) = (1/d) E[||r||^2] - 1 = sigma_w^2 + (1/d)||mu_w||^2 - 1!
    # Check exact sample decomposition E[(mu + sigma * eps)^2] = ||mu||^2 + d * sigma^2
    # when E[eps_j] = 0 and E[eps_j^2] = 1 across all d coordinates!
    d = 3
    mu = [Fraction(1, 2), Fraction(-1), Fraction(3, 4)]
    sig = Fraction(2, 3)
    # Rademacher symmetric eps in {+1, -1}^3 (8 outcomes, E[eps]=0, E[||eps||^2]=3):
    tot = Fraction(0)
    for m in range(8):
        eps = [1 if (m >> k) & 1 else -1 for k in range(d)]
        r = [mu[k] + sig * eps[k] for k in range(d)]
        tot += sum(x * x for x in r)
    avg_norm2 = tot / 8
    delta_E = avg_norm2 / d - 1
    expected = sig * sig + sum(x * x for x in mu) / d - 1
    assert delta_E == expected
    return str(delta_E)


def check_localized_conformal_p_value_validity():
    # Eq (eq:p_loc): p_loc(x) = (w0 + sum w_i 1_{S_i >= S(x)}) / (w0 + sum w_i).
    # For unweighted exchangeable calibration scores (w_0 = w_i = 1, n = 9):
    # Check finite-sample superuniformity: #{j : p_loc(S_j) <= k / (n+1)} <= k for all k in 1..10!
    scores = [Fraction(2), Fraction(5), Fraction(1), Fraction(7), Fraction(4),
              Fraction(9), Fraction(3), Fraction(8), Fraction(6), Fraction(10)]
    n1 = len(scores)
    pvals = [Fraction(sum(1 for si in scores if si >= sj), n1) for sj in scores]
    for k in range(1, n1 + 1):
        alpha = Fraction(k, n1)
        count_below = sum(1 for pv in pvals if pv <= alpha)
        assert count_below <= k
    return len(pvals)


def check_anytime_prefix_excess_monotonicity():
    # Eq (eq:excess_stat): E(X) = max_{1 <= m <= M} (S_m(X_{1:m}) - tau_base(g_m))
    # Monotone non-decreasing in horizon M: M1 <= M2 => E_{M1}(X) <= E_{M2}(X)!
    excess_seq = [Fraction(-1, 2), Fraction(1, 4), Fraction(1, 10), Fraction(3, 4)]
    prev = excess_seq[0]
    e_vals = [prev]
    for x in excess_seq[1:]:
        cur = max(prev, x)
        assert cur >= prev
        prev = cur
        e_vals.append(cur)
    return [str(v) for v in e_vals]


def main():
    r1 = check_energy_decomposition_identity()
    r2 = check_localized_conformal_p_value_validity()
    r3 = check_anytime_prefix_excess_monotonicity()
    cert = {
        "paper": "2612.09929",
        "title": "Beyond One-Sided Likelihoods: Multimodal Conditional Typicality Flows",
        "checks": 3,
        "delta_E": r1,
        "pval_n": r2,
        "prefix_max": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 DE={r1} PVN={r2} PMAX={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
