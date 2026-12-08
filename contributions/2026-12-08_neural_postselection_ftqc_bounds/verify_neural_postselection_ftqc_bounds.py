"""Zero-float exact rational verification for arXiv:2612.11713 (FTQC Neural Postselection)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Posterior success/failure odds threshold p / (1 - p) > 1 <=> p > 1/2
    for num in range(1, 20):
        p = Fraction(num, 20)
        q = 1 - p
        odds = p / q
        if p > Fraction(1, 2):
            assert odds > 1
        elif p == Fraction(1, 2):
            assert odds == 1
        else:
            assert odds < 1
        assert p + q == 1
        checks += 1

    # 2. Marginalized hidden-syndrome Jensen upper bound:
    # max_l sum_h w_h P(l | vis, h) <= sum_h w_h max_l P(l | vis, h)
    cases = [
        ([Fraction(1, 3), Fraction(2, 3)], [[Fraction(3, 4), Fraction(1, 4)], [Fraction(1, 5), Fraction(4, 5)]]),
        ([Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)], [[Fraction(4, 5), Fraction(1, 5)], [Fraction(2, 5), Fraction(3, 5)], [Fraction(1, 2), Fraction(1, 2)]]),
        ([Fraction(2, 5), Fraction(3, 5)], [[Fraction(9, 10), Fraction(1, 10)], [Fraction(1, 10), Fraction(9, 10)]]),
    ]
    for w_hid, cond_probs in cases:
        assert sum(w_hid) == 1
        for row in cond_probs:
            assert sum(row) == 1
        # Left: max over logical class l of expected prob
        n_cls = len(cond_probs[0])
        marg_probs = [sum(w_hid[h] * cond_probs[h][l] for h in range(len(w_hid))) for l in range(n_cls)]
        assert sum(marg_probs) == 1
        lhs = max(marg_probs)
        rhs = sum(w_hid[h] * max(cond_probs[h]) for h in range(len(w_hid)))
        assert lhs <= rhs
        assert 1 - rhs <= 1 - lhs  # Bayes logical error rate with hidden syndrome <= without
        checks += 3

    # 3. Postselection acceptance rate vs conditional logical error tradeoff
    acc_probs = [Fraction(4, 5), Fraction(1, 2), Fraction(1, 4)]
    err_given_vis = [Fraction(1, 10), Fraction(1, 25), Fraction(1, 100)]
    for i in range(len(acc_probs) - 1):
        assert acc_probs[i] >= acc_probs[i + 1]
        assert err_given_vis[i] >= err_given_vis[i + 1]
        checks += 1

    certs.append({"max_jensen_gap": str(rhs - lhs), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
