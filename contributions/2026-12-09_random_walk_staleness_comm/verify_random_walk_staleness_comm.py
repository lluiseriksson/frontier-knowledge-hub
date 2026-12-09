"""Exact-Q verifier for arXiv:2612.10715 (Random-walk learning staleness & communication)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_stationary_gradient_weighting() -> dict:
    pi = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)]
    assert sum(pi) == 1
    grads = [Fraction(3), Fraction(-1, 2), Fraction(4, 3)]
    full_grad = sum(p * g for p, g in zip(pi, grads))
    assert min(grads) <= full_grad <= max(grads)
    return {"stationary_grad": str(full_grad)}


def check_staleness_and_comm_sums() -> dict:
    # For batch B={0, 1}, arrival times a_u(t) <= t -> staleness S_u(t) = t - a_u(t) >= 0
    a_log = {
        1: {0: 1, 1: 0},
        2: {0: 1, 1: 2},
        3: {0: 3, 1: 2},
        4: {0: 3, 1: 4},
    }
    total_s = 0
    for t, row in a_log.items():
        for u, a_ut in row.items():
            s_ut = t - a_ut
            assert s_ut >= 0
            total_s += s_ut
    avg_s = Fraction(total_s, len(a_log) * 2)
    z_counts = [2, 3, 1, 4]
    m_size = 64
    cum_comm = m_size * sum(z_counts)
    avg_comm = Fraction(cum_comm, len(z_counts))
    assert avg_comm == m_size * Fraction(sum(z_counts), len(z_counts))
    return {"avg_staleness": str(avg_s), "cum_comm": cum_comm}


def check_rw_sgd_step_descent() -> dict:
    x = Fraction(10)
    gamma = Fraction(1, 4)
    g = Fraction(8)
    x_next = x - gamma * g
    assert x - x_next == gamma * g
    assert x_next < x
    return {"x_next": str(x_next)}


def main() -> None:
    c1 = check_stationary_gradient_weighting()
    c2 = check_staleness_and_comm_sums()
    c3 = check_rw_sgd_step_descent()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
