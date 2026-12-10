"""Exact zero-float verifier for arXiv:2612.08619 (STARS-RL Learning-Rate & Strategy Switching)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Rescorla-Wagner convex interpolation Q_{t+1} = (1-alpha)*Q_t + alpha*R_t boundedness (eq:huysupdate)
    alpha = Fraction(1, 4)
    q = Fraction(1, 2)
    rewards = [Fraction(1), Fraction(1), Fraction(0), Fraction(1)]
    for r in rewards:
        lo, hi = min(q, r), max(q, r)
        q_next = q + alpha * (r - q)
        assert q_next == (Fraction(1) - alpha) * q + alpha * r
        assert lo <= q_next <= hi
        q = q_next
    # Exact final value after [1, 1, 0, 1]: 1/2 -> 5/8 -> 23/32 -> 69/128 -> 335/512:
    assert q == Fraction(335, 512)
    checks_passed += 1

    # Check 2: Asymmetric generalization contrast Delta_tilde Q(s) = zeta*Delta Q(s) + (1-zeta)*Delta Q(1-s) convex hull (eq:prtchoice)
    dq = [Fraction(4, 5), Fraction(-1, 5)]
    for zeta in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1)):
        dt0 = zeta * dq[0] + (Fraction(1) - zeta) * dq[1]
        dt1 = zeta * dq[1] + (Fraction(1) - zeta) * dq[0]
        assert dt0 + dt1 == dq[0] + dq[1] == Fraction(3, 5)
        assert min(dq) <= dt0 <= max(dq) and min(dq) <= dt1 <= max(dq)
    checks_passed += 1

    # Check 3: IGT utility step u_t & forgetting decay/choice trace recurrence (eq:igtutility, table)
    lam = Fraction(3, 2)
    xi = Fraction(1, 5)
    phi_q = Fraction(1, 10)
    k_chosen = Fraction(1)
    k_next_chosen = Fraction(1) + (Fraction(1) - xi) * k_chosen
    assert k_next_chosen == Fraction(9, 5)
    q_other = Fraction(2, 3)
    assert (Fraction(1) - phi_q) * q_other == Fraction(3, 5)
    u_gain = Fraction(1) - lam * Fraction(0)
    u_loss = Fraction(0) - lam * Fraction(1)
    assert u_gain == Fraction(1) and u_loss == Fraction(-3, 2)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08619",
        "checks": checks_passed,
        "q_final": str(q),
        "k_next_chosen": str(k_next_chosen),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
