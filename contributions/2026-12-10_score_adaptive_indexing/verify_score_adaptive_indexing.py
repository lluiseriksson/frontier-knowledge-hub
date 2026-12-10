"""Exact zero-float verifier for arXiv:2612.09048 (Score-Adaptive Sparse Indexing)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mean_vec(vecs: list[list[Fraction]]) -> list[Fraction]:
    n = Fraction(len(vecs))
    dim = len(vecs[0])
    return [sum((v[j] for v in vecs), Fraction(0)) / n for j in range(dim)]


def sse_direct(vecs: list[list[Fraction]]) -> Fraction:
    mu = mean_vec(vecs)
    return sum((v[j] - mu[j]) ** 2 for v in vecs for j in range(len(mu)))


def sse_parallel(vecs: list[list[Fraction]]) -> Fraction:
    mu = mean_vec(vecs)
    sum_sq = sum(v[j] ** 2 for v in vecs for j in range(len(mu)))
    return sum_sq - Fraction(len(vecs)) * sum(m * m for m in mu)


def ward_cost(a: list[list[Fraction]], b: list[list[Fraction]]) -> Fraction:
    mu_a = mean_vec(a)
    mu_b = mean_vec(b)
    na, nb = Fraction(len(a)), Fraction(len(b))
    sq_diff = sum((mu_a[j] - mu_b[j]) ** 2 for j in range(len(mu_a)))
    return (na * nb / (na + nb)) * sq_diff


def main() -> None:
    checks_passed = 0

    # Check 1: Parallel SSE formula E_K(b) = sum ||k_t||^2 - |b| ||mu_b||^2 (eq:key-sse)
    block_a = [[Fraction(1, 2), Fraction(3)], [Fraction(-1, 2), Fraction(1)], [Fraction(3, 2), Fraction(2)]]
    block_b = [[Fraction(2), Fraction(-1)], [Fraction(4), Fraction(1)]]
    assert sse_direct(block_a) == sse_parallel(block_a)
    assert sse_direct(block_b) == sse_parallel(block_b)
    checks_passed += 1

    # Check 2: Ward merge cost identity E_K(a U b) == E_K(a) + E_K(b) + Delta_K(a, b) (eq:ward-key)
    merged = block_a + block_b
    delta_ab = ward_cost(block_a, block_b)
    assert delta_ab >= Fraction(0)
    assert sse_direct(merged) == sse_direct(block_a) + sse_direct(block_b) + delta_ab
    checks_passed += 1

    # Check 3: Lagrangian DP split rule F_b(lambda) = min(E_K(b) + lambda, F_l + F_r) & sandwich (eq:dp, eq:budget-certificate)
    ek_parent = sse_direct(merged)
    ek_children = sse_direct(block_a) + sse_direct(block_b)
    for lam in (Fraction(1), Fraction(5), Fraction(20)):
        keep_cost = ek_parent + lam
        split_cost = (sse_direct(block_a) + lam) + (sse_direct(block_b) + lam)
        f_parent = min(keep_cost, split_cost)
        # Split iff delta_ab > lam
        assert (split_cost < keep_cost) == (delta_ab > lam)
        # Lagrangian lower bound L_{M0}(lambda) = f_parent - lam * M0 <= U_{M0}
        m0 = Fraction(2)
        assert f_parent - lam * m0 <= ek_children
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09048",
        "checks": checks_passed,
        "sse_merged": str(sse_direct(merged)),
        "ward_cost": str(delta_ab),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
