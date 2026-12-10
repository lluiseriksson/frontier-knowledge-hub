"""Exact zero-float verifier for arXiv:2612.09415 (CoTaP Co-Evolving Tools)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:grpo_advantage / eq:pooled_advantage exact zero-mean and variance conservation
    rewards = [Fraction(1, 2), Fraction(1, 1), Fraction(0, 1), Fraction(3, 4), Fraction(1, 4)]
    r_bar = sum(rewards) / len(rewards)
    centered = [r - r_bar for r in rewards]
    assert sum(centered) == 0
    var_sum = sum(c * c for c in centered)
    raw_var_sum = sum(r * r for r in rewards) - len(rewards) * r_bar * r_bar
    assert var_sum == raw_var_sum
    checks += 1

    # Check 2: eq:pilot_weight peak bound w = lam * gamma * p / (p + gamma)^2 <= lam / 4
    lam = Fraction(4, 5)
    gamma = Fraction(3, 10)
    peak_w = lam * gamma * gamma / ((gamma + gamma) ** 2)
    assert peak_w == lam / 4
    for p in [Fraction(1, 10), Fraction(3, 10), Fraction(3, 5), Fraction(9, 10)]:
        w = lam * gamma * p / ((p + gamma) ** 2)
        assert Fraction(0) < w <= lam / 4
        if p == gamma:
            assert w == lam / 4
    checks += 1

    # Check 3: eq:tool_gate admission threshold Delta_c >= 0 across M rollouts
    chi_after = [[1, 1, 0, 1], [1, 0, 1, 1]]
    chi_before = [[0, 1, 0, 1], [1, 0, 0, 1]]
    M = 4
    Delta_c = sum(
        Fraction(sum(chi_after[x][s] - chi_before[x][s] for s in range(M)), M)
        for x in range(2)
    )
    assert Delta_c == Fraction(1, 2) and Delta_c >= 0
    checks += 1

    payload = {
        "r_bar": str(r_bar),
        "var_sum": str(var_sum),
        "peak_w": str(peak_w),
        "Delta_c": str(Delta_c),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
