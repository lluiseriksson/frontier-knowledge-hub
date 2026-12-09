"""Exact-Q verifier for arXiv:2612.10478 (PERA Polarity-Aware Review Retrieval Similarity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_polarity_partition_and_sim_bounds() -> dict:
    # From eq: a_p = sum I[s_i >= tau], r_p = n_p - a_p => 0 <= a_p <= n_p and a_p + r_p == n_p
    # Polarity pattern similarity sim_pattern = 1 - |a_p/n_p - a_q/n_q| in [0, 1] with symmetry and sim(p,p)==1
    n_p, a_p = 8, 5
    n_q, a_q = 6, 3
    r_p = n_p - a_p
    assert a_p + r_p == n_p
    sim_pq = 1 - abs(Fraction(a_p, n_p) - Fraction(a_q, n_q))
    sim_qp = 1 - abs(Fraction(a_q, n_q) - Fraction(a_p, n_p))
    sim_pp = 1 - abs(Fraction(a_p, n_p) - Fraction(a_p, n_p))
    assert sim_pq == sim_qp == Fraction(7, 8)
    assert Fraction(0) <= sim_pq <= 1 and sim_pp == 1
    return {"sim_pq": str(sim_pq), "r_p": r_p}


def check_same_length_case_consistency() -> dict:
    # Verify both branches coincide when n_p == n_q: 1 - |a_p - a_q|/n_p == 1 - |a_p/n_p - a_q/n_q|
    n = 10
    for a_p in range(n + 1):
        for a_q in range(n + 1):
            b1 = 1 - Fraction(abs(a_p - a_q), n)
            b2 = 1 - abs(Fraction(a_p, n) - Fraction(a_q, n))
            assert b1 == b2 and 0 <= b1 <= 1
    return {"checked_pairs": (n + 1) ** 2}


def check_semantic_cauchy_schwarz_proxy() -> dict:
    # Integer embedding vectors u, v satisfy (u . v)^2 <= ||u||^2 * ||v||^2 => cos^2 <= 1
    u = [Fraction(2), Fraction(-1), Fraction(3), Fraction(1)]
    v = [Fraction(1), Fraction(2), Fraction(-1), Fraction(4)]
    dot = sum(x * y for x, y in zip(u, v))
    nu = sum(x * x for x in u)
    nv = sum(y * y for y in v)
    cos_sq = Fraction(dot * dot, nu * nv)
    assert Fraction(0) <= cos_sq <= 1
    return {"cos_sq": str(cos_sq)}


def main() -> None:
    c1 = check_polarity_partition_and_sim_bounds()
    c2 = check_same_length_case_consistency()
    c3 = check_semantic_cauchy_schwarz_proxy()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
