"""Exact zero-float verifier for arXiv:2612.09146 (Crosscut Model for Discovery)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def floyd_warshall_dists(n: int, edges: list[tuple[int, int]]) -> list[list[int | None]]:
    dist: list[list[int | None]] = [[0 if i == j else None for j in range(n)] for i in range(n)]
    for u, v in edges:
        if u != v:
            dist[u][v] = 1
            dist[v][u] = 1
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik is None:
                continue
            for j in range(n):
                dkj = dist[k][j]
                if dkj is None:
                    continue
                cand = dik + dkj
                cur = dist[i][j]
                if cur is None or cand < cur:
                    dist[i][j] = cand
    return dist


def accessibility(n: int, edges: list[tuple[int, int]], W: list[list[Fraction]], rho: Fraction) -> Fraction:
    dist = floyd_warshall_dists(n, edges)
    total = Fraction(0)
    for v in range(n):
        for u in range(n):
            d = dist[v][u]
            if d is not None:
                total += W[v][u] * (rho ** d)
    return total


def main() -> None:
    checks_passed = 0

    n = 6
    rho = Fraction(1, 2)
    base_edges = [(0, 1), (1, 2), (3, 4), (4, 5)]
    W = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for v in range(n):
        for u in range(n):
            if v != u:
                W[v][u] = Fraction(1, 1 + abs(v - u))

    f0 = accessibility(n, base_edges, W, rho)
    j_edges = [(2, 3)]
    f1 = accessibility(n, base_edges + j_edges, W, rho)
    sig = f1 - f0
    assert sig >= 0

    d0 = floyd_warshall_dists(n, base_edges)
    d1 = floyd_warshall_dists(n, base_edges + j_edges)
    span_sum = Fraction(0)
    for v in range(n):
        for u in range(n):
            old_d = d0[v][u]
            new_d = d1[v][u]
            if old_d is None and new_d is not None:
                span_sum += W[v][u] * (rho ** new_d)
            elif old_d is not None and new_d is not None:
                assert new_d <= old_d
                span_sum += W[v][u] * (rho ** new_d) * (Fraction(1) - rho ** (old_d - new_d))
    assert span_sum == sig
    checks_passed += 1

    j2 = [(0, 2), (2, 3)]
    f2 = accessibility(n, base_edges + j2, W, rho)
    sig2 = f2 - f0
    d2 = floyd_warshall_dists(n, base_edges + j2)
    A = {0, 1, 2}
    B = {3, 4, 5}
    sig_a_to_b = Fraction(0)
    sig_b_to_a = Fraction(0)
    sig_within = Fraction(0)
    for v in range(n):
        for u in range(n):
            old_term = Fraction(0) if d0[v][u] is None else (rho ** d0[v][u])
            new_term = Fraction(0) if d2[v][u] is None else (rho ** d2[v][u])
            delta = W[v][u] * (new_term - old_term)
            assert delta >= 0
            if u in A and v in B:
                sig_a_to_b += delta
            elif u in B and v in A:
                sig_b_to_a += delta
            else:
                sig_within += delta
    assert sig_within >= 0
    assert sig_a_to_b + sig_b_to_a + sig_within == sig2
    checks_passed += 1

    y_vals = [Fraction(2), Fraction(4), Fraction(6), Fraction(8)]
    mean_y = sum(y_vals) / len(y_vals)
    var_y = sum((y - mean_y) ** 2 for y in y_vals) / len(y_vals)
    q_before = var_y
    q_after = Fraction(1, 5) * var_y
    w_vu = (q_before - q_after) / var_y
    assert Fraction(0) <= w_vu <= Fraction(1)
    assert w_vu == Fraction(4, 5)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09146",
        "checks": checks_passed,
        "sig_single": str(sig),
        "sig_within": str(sig_within),
        "sig_cross": str(sig_a_to_b + sig_b_to_a),
        "w_vu": str(w_vu),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
