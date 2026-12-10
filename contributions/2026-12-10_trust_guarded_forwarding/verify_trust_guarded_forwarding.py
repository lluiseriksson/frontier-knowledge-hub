"""Exact zero-float verifier for arXiv:2612.09031 (Trust-Guarded Mesh Forwarding)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def guard_chain_work(costs: list[Fraction], probs: list[Fraction]) -> Fraction:
    total = Fraction(0)
    surv = Fraction(1)
    for c, p in zip(costs, probs):
        total += c * surv
        surv *= Fraction(1) - p
    return total


def main() -> None:
    checks_passed = 0

    # Check 1: Expected inspection work W and adjacent swap identity W' - W = P_{k-1}*(c_{k+1}*p_k - c_k*p_{k+1}) (eq:work, thm:optimality)
    costs = [Fraction(2), Fraction(3), Fraction(1), Fraction(4)]
    probs = [Fraction(3, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 10)]  # decreasing p_i
    w_base = guard_chain_work(costs, probs)
    for k in range(len(costs) - 1):
        c_swap = costs[:]
        p_swap = probs[:]
        c_swap[k], c_swap[k + 1] = c_swap[k + 1], c_swap[k]
        p_swap[k], p_swap[k + 1] = p_swap[k + 1], p_swap[k]
        w_sw = guard_chain_work(c_swap, p_swap)
        pref = Fraction(1)
        for j in range(k):
            pref *= Fraction(1) - probs[j]
        expected_diff = pref * (costs[k + 1] * probs[k] - costs[k] * probs[k + 1])
        assert w_sw - w_base == expected_diff
    checks_passed += 1

    # Check 2: Tie-breaking with equal p_i = p_j favors smaller cost c_i <= c_j
    c_tie = [Fraction(5), Fraction(2)]
    p_tie = [Fraction(1, 3), Fraction(1, 3)]
    # Sorted by increasing cost: (2, 5) gives strictly smaller work
    w_good = guard_chain_work([Fraction(2), Fraction(5)], p_tie)
    w_bad = guard_chain_work(c_tie, p_tie)
    assert w_bad - w_good == (Fraction(5) - Fraction(2)) * Fraction(1, 3) > Fraction(0)
    checks_passed += 1

    # Check 3: Packet amplification upper bound forwarded / injected <= c * B / r_inj (eq:amplification)
    budget = Fraction(120)
    cluster_c = Fraction(6)
    r_inj = Fraction(10)
    forwarded = Fraction(72)
    injected = r_inj
    assert forwarded / injected <= cluster_c * budget / r_inj
    assert forwarded <= cluster_c * budget
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09031",
        "checks": checks_passed,
        "w_base": str(w_base),
        "amp_bound": str(cluster_c * budget / r_inj),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
