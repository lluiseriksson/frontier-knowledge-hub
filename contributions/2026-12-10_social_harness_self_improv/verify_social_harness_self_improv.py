"""Exact zero-float verifier for arXiv:2612.08766 (Social Harness Continual Self-Improvement)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Counterfactual policy evaluation difference & antisymmetric telescoping (eq:avg)
    r_h = [Fraction(3, 4), Fraction(1, 2), Fraction(5, 8), Fraction(2, 5)]
    r_hp = [Fraction(4, 5), Fraction(1, 2), Fraction(7, 8), Fraction(1, 5)]
    r_hpp = [Fraction(9, 10), Fraction(3, 5), Fraction(7, 8), Fraction(3, 10)]
    deltas_1 = [rp - r for r, rp in zip(r_h, r_hp)]
    deltas_2 = [rpp - rp for rp, rpp in zip(r_hp, r_hpp)]
    deltas_tot = [rpp - r for r, rpp in zip(r_h, r_hpp)]
    assert sum(deltas_1) + sum(deltas_2) == sum(deltas_tot)
    hat_delta_1 = sum(deltas_1) / Fraction(len(deltas_1))
    assert hat_delta_1 == Fraction(1, 40)
    checks_passed += 1

    # Check 2: Win rate (WR), regression rate (RR), tie rate (TR) exact simplex identity (eq:rates)
    n_sc = len(deltas_1)
    wins = sum(1 for d in deltas_1 if d > 0)
    losses = sum(1 for d in deltas_1 if d < 0)
    ties = sum(1 for d in deltas_1 if d == 0)
    wr = Fraction(wins, n_sc)
    rr = Fraction(losses, n_sc)
    tr = Fraction(ties, n_sc)
    assert wr + rr + tr == Fraction(1)
    assert wr == Fraction(1, 2) and rr == Fraction(1, 4) and tr == Fraction(1, 4)
    checks_passed += 1

    # Check 3: Empirical policy average invariance across Monte Carlo rollouts (eq:actions)
    m_rolls = 3
    rollouts_h = [[Fraction(1, 2), Fraction(3, 4), Fraction(1)], [Fraction(2, 5), Fraction(2, 5), Fraction(2, 5)]]
    means_h = [sum(row) / Fraction(m_rolls) for row in rollouts_h]
    assert means_h == [Fraction(3, 4), Fraction(2, 5)]
    assert sum(means_h) == sum(sum(row) for row in rollouts_h) / Fraction(m_rolls)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08766",
        "checks": checks_passed,
        "hat_delta_1": str(hat_delta_1),
        "rates": [str(wr), str(rr), str(tr)],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
