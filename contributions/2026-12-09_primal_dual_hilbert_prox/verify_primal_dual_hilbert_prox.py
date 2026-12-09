"""Exact-Q verifier for arXiv:2612.10517 (Adaptive Primal-Dual Algorithm & Hilbert Proximal Cosine Law)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_hilbert_three_point_cosine_identity() -> dict:
    # From UsefulLemma1 (eq 14a): 2<u-v, u-w> == ||u-v||^2 + ||u-w||^2 - ||v-w||^2 across R^3
    u = [Fraction(2), Fraction(-1, 2), Fraction(3, 4)]
    v = [Fraction(1, 3), Fraction(5, 2), Fraction(-1)]
    w = [Fraction(-2, 3), Fraction(1, 4), Fraction(7, 4)]

    def sq_diff(a, b) -> Fraction:
        return sum((x - y) * (x - y) for x, y in zip(a, b))

    lhs = 2 * sum((u[i] - v[i]) * (u[i] - w[i]) for i in range(3))
    rhs = sq_diff(u, v) + sq_diff(u, w) - sq_diff(v, w)
    assert lhs == rhs
    return {"two_inner_prod": str(lhs)}


def check_proximal_variational_inequality() -> dict:
    # From usefullemma3: for f(x) = (1/2)x^2 and v in Q, tau > 0, p = v / (1 + tau)
    v = Fraction(5, 2)
    tau = Fraction(3, 4)
    p = Fraction(v, 1 + tau)
    assert p == Fraction(10, 7)

    def f(x: Fraction) -> Fraction:
        return Fraction(x * x, 2)

    slacks = []
    for u in [Fraction(-1), Fraction(0), p, Fraction(2), Fraction(4)]:
        lhs = (v - p) * (u - p)
        rhs = tau * (f(u) - f(p))
        assert rhs - lhs == Fraction(tau, 2) * (u - p) ** 2 >= 0
        slacks.append(rhs - lhs)
    assert slacks[2] == 0
    return {"prox_p": str(p), "max_slack": str(max(slacks))}


def check_convex_combination_norm_identity() -> dict:
    # ||theta u + (1-theta)v||^2 + theta(1-theta)||u-v||^2 == theta||u||^2 + (1-theta)||v||^2
    u = [Fraction(1, 2), Fraction(-3, 2)]
    v = [Fraction(2), Fraction(1, 4)]
    theta = Fraction(2, 5)
    comb = [theta * ui + (1 - theta) * vi for ui, vi in zip(u, v)]
    norm_sq = lambda a: sum(x * x for x in a)
    diff_sq = sum((ui - vi) ** 2 for ui, vi in zip(u, v))
    lhs = norm_sq(comb) + theta * (1 - theta) * diff_sq
    rhs = theta * norm_sq(u) + (1 - theta) * norm_sq(v)
    assert lhs == rhs
    return {"comb_identity": str(lhs)}


def main() -> None:
    c1 = check_hilbert_three_point_cosine_identity()
    c2 = check_proximal_variational_inequality()
    c3 = check_convex_combination_norm_identity()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
