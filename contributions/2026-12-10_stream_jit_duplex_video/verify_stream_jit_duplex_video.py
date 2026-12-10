"""Exact zero-float verifier for arXiv:2612.15490 (StreamJIT Duplex Proactive Video Interaction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Remaining latency reduction l_t^remain = max(0, c_t - d_t) <= c_t strictly for duplex precomputation d_t > 0 (eq:remaining_latency)
    cases = [(Fraction(5), Fraction(2)), (Fraction(3), Fraction(5)), (Fraction(4), Fraction(4))]
    for c_t, d_t in cases:
        l_rem = max(Fraction(0), c_t - d_t)
        assert Fraction(0) <= l_rem < c_t
    assert max(Fraction(0), Fraction(5) - Fraction(2)) == Fraction(3)
    checks_passed += 1

    # Check 2: Sequence supervision forward DP recurrence conservation and exact window matching (eq:matching_window, eq:sequence_recurrence)
    # T = 3 steps, K = 2 events. With unconstrained window M_ij = 1, sum_{j=0..K} alpha_T(j) captures cumulative survival <= 1
    p_probs = [Fraction(1, 2), Fraction(2, 3), Fraction(1, 4)]
    match_win = [
        [1, 0],  # t=0 matches event 1 only
        [1, 1],  # t=1 matches event 1 or 2
        [0, 1],  # t=2 matches event 2 only
    ]
    alpha = [Fraction(1), Fraction(0), Fraction(0)]
    for i in range(3):
        p_i = p_probs[i]
        new_alpha = [Fraction(0), Fraction(0), Fraction(0)]
        new_alpha[0] = (Fraction(1) - p_i) * alpha[0]
        for j in (1, 2):
            m_ij = match_win[i][j - 1]
            new_alpha[j] = (Fraction(1) - p_i) * alpha[j] + m_ij * p_i * alpha[j - 1]
        alpha = new_alpha
        assert all(Fraction(0) <= val <= Fraction(1) for val in alpha)
        assert sum(alpha) <= Fraction(1)
    # Exact check of alpha_3(2): aligned events occur at (t0, t1), (t0, t2), or (t1, t2):
    # t0->1 (1/2) & t1->2 (2/3) & t2 quiet (3/4) = 1/4
    # t0->1 (1/2) & t1 quiet (1/3) & t2->2 (1/4) = 1/24
    # t0 quiet (1/2) & t1->1 (2/3) & t2->2 (1/4) = 1/12
    expected_alpha_2 = Fraction(1, 4) + Fraction(1, 24) + Fraction(1, 12)
    assert alpha[2] == expected_alpha_2 == Fraction(3, 8)
    checks_passed += 1

    # Check 3: Request Fulfillment Rate (RFR) exact rational calculation across single, recurring, and no-event requests (eq:rfr)
    # Single: (h=1, |T|=1, |A|=1) -> pass; Recurring: (h=2, |T|=2, |A|=2) -> pass; No-event: (h=0, |T|=0, |A|=0) -> pass; Over-trigger: (1, 1, 2) -> fail
    reqs = [(1, 1, 1), (2, 2, 2), (0, 0, 0), (1, 1, 2), (2, 2, 1)]
    rfr = Fraction(sum(1 for h_r, t_r, a_r in reqs if h_r == t_r == a_r), len(reqs))
    assert rfr == Fraction(3, 5)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15490",
        "alpha_3_2": str(alpha[2]),
        "rfr": str(rfr),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
