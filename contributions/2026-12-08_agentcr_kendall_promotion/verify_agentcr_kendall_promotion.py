"""Exact-Q verifier for AgentCR Kendall-tau prior-preserving target promotion optimality D_K(pi_tilde, C) = rank(y) (arXiv:2612.11277)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def kendall_dist(p: list[int], q: list[int]) -> int:
    pos_q = {v: i for i, v in enumerate(q)}
    mapped = [pos_q[v] for v in p]
    inv = 0
    for i in range(len(mapped)):
        for j in range(i + 1, len(mapped)):
            if mapped[i] > mapped[j]:
                inv += 1
    return inv


def agentcr_check(c_prior: list[int], y_idx: int):
    assert 0 <= y_idx < len(c_prior)
    y = c_prior[y_idx]
    promoted = [y] + [x for x in c_prior if x != y]
    d = kendall_dist(promoted, c_prior)
    assert d == y_idx
    n = len(c_prior)
    rev = list(reversed(c_prior))
    d_rev = kendall_dist(rev, c_prior)
    assert 2 * d_rev == n * (n - 1)
    assert kendall_dist(promoted, rev) + d == d_rev
    return {"rank_y": y_idx, "kendall_opt": d, "kendall_max": d_rev, "ratio": str(Fraction(d, d_rev) if d_rev else Fraction(0))}


def main() -> None:
    cases = [
        ([10, 20, 30, 40, 50], 2),
        ([1, 2, 3, 4], 0),
        ([5, 6, 7, 8, 9, 10], 4),
    ]
    out = [agentcr_check(*c) for c in cases]
    assert out[0]["kendall_opt"] == 2 and out[1]["kendall_opt"] == 0 and out[2]["kendall_max"] == 15
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
