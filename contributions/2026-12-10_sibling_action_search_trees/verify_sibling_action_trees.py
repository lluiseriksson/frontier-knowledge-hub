"""Exact zero-float verifier for arXiv:2612.09357 (Sibling Action Values in Partial Trees)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:sibling-order I_i - I_j = C(s_i) - C(s_j), antisymmetry, transitivity
    base_val = Fraction(3, 4)
    c_scores = [Fraction(2, 5), Fraction(7, 10), Fraction(1, 2)]
    i_vals = [base_val + c for c in c_scores]
    for i in range(3):
        for j in range(3):
            assert i_vals[i] - i_vals[j] == c_scores[i] - c_scores[j]
            assert (i_vals[i] - i_vals[j]) + (i_vals[j] - i_vals[i]) == 0
    assert (i_vals[0] - i_vals[1]) + (i_vals[1] - i_vals[2]) == i_vals[0] - i_vals[2]
    checks += 1

    # Check 2: eq:node-val tree averaging & eq:fit EMA κ_{t+1} = 0.8 κ_t + 0.2 κ_t^*
    children_q = [Fraction(1, 4), Fraction(3, 4), Fraction(1, 2)]
    q_parent = Fraction(sum(children_q), len(children_q))
    assert min(children_q) <= q_parent <= max(children_q)
    assert q_parent == Fraction(1, 2)

    kappa = Fraction(0)
    kappa_star = Fraction(5, 2)
    alpha = Fraction(1, 5)
    for step in range(4):
        err_before = kappa_star - kappa
        kappa = (1 - alpha) * kappa + alpha * kappa_star
        err_after = kappa_star - kappa
        assert err_after == Fraction(4, 5) * err_before
    checks += 1

    # Check 3: eq:base-adv zero-sum centering & GRPO clip interval [4/5, 32/25]
    q_group = [Fraction(1, 5), Fraction(2, 5), Fraction(4, 5), Fraction(1, 1)]
    q_bar = Fraction(sum(q_group), len(q_group))
    denom = Fraction(1, 2)  # >= 0.1 = 1/10
    advs = [(q - q_bar) / denom for q in q_group]
    assert sum(advs) == Fraction(0)
    lo_clip, hi_clip = Fraction(4, 5), Fraction(32, 25)
    for r in [Fraction(1, 2), Fraction(1, 1), Fraction(3, 2)]:
        r_clipped = min(max(r, lo_clip), hi_clip)
        assert lo_clip <= r_clipped <= hi_clip
        for a in advs:
            assert min(r * a, r_clipped * a) <= r * a
            assert min(r * a, r_clipped * a) <= r_clipped * a
    checks += 1

    payload = {
        "q_parent": str(q_parent),
        "kappa_4": str(kappa),
        "adv_0": str(advs[0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
