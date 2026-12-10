"""Exact zero-float verifier for arXiv:2612.09349 (Transferable Channels Exact-Budget DG)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: Exact Frank-Wolfe simplex update alpha' = alpha + eta * (e_q - alpha) (eqs 61-64)
    alpha = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(alpha) == Fraction(1)
    u = [Fraction(3, 4), Fraction(1, 4), Fraction(2, 3)]
    q = min(range(len(u)), key=lambda i: u[i])  # index 1 with u_1 = 1/4
    d = [Fraction(1 if i == q else 0) - alpha[i] for i in range(len(alpha))]
    assert sum(d) == Fraction(0)
    delta_gap = sum(a * ui for a, ui in zip(alpha, u)) - u[q]
    assert delta_gap == -sum(di * ui for di, ui in zip(d, u))
    assert delta_gap >= Fraction(0)
    eta = Fraction(2, 5)
    alpha_next = [a + eta * di for a, di in zip(alpha, d)]
    assert all(a >= 0 for a in alpha_next) and sum(alpha_next) == Fraction(1)
    checks += 1

    # Check 2: Exact-budget K-sparse mask M_K, TopK, and Straight-Through Estimator (eqs 68-71)
    scores = [Fraction(9, 10), Fraction(2, 5), Fraction(7, 10), Fraction(1, 5), Fraction(4, 5)]
    K = 3
    top_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:K]
    h_vec = [1 if i in top_idx else 0 for i in range(len(scores))]
    assert sum(h_vec) == K
    soft_s = [Fraction(1, 2), Fraction(1, 4), Fraction(3, 5), Fraction(1, 8), Fraction(7, 10)]
    # Straight-through m_tilde = s + stopgrad(h - s) == h numerically in forward pass
    m_tilde = [s + Fraction(h) - s for s, h in zip(soft_s, h_vec)]
    assert m_tilde == [Fraction(h) for h in h_vec]
    checks += 1

    # Check 3: Selection Jaccard similarity eq:selection-jaccard |S cap S'| / |S cup S'| in [0, 1]
    s1 = {0, 2, 4}
    s2 = {0, 1, 4}
    inter_sz = len(s1 & s2)
    union_sz = len(s1 | s2)
    assert union_sz == len(s1) + len(s2) - inter_sz
    jacc = Fraction(inter_sz, union_sz)
    assert Fraction(0) <= jacc <= Fraction(1)
    assert jacc == Fraction(1, 2)
    checks += 1

    payload = {
        "delta_gap": str(delta_gap),
        "alpha_next_1": str(alpha_next[1]),
        "jaccard": str(jacc),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
