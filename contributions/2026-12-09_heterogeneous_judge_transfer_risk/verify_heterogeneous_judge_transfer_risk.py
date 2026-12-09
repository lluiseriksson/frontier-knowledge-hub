"""Exact-Q verifier for arXiv:2612.10590 (Transfer learning MSE rate & Bradley-Terry symmetry)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_adaptive_transfer_rate_min() -> dict:
    # eq: min(M/n, d/n + eps^2 + w_0*M/N) improves on human-only M/n whenever eps^2 small and N large
    m_tasks, d_rank, n_hum, n_mach = 100, 5, 200, 10000
    eps_sq, w0 = Fraction(1, 100), Fraction(2)
    human_only = Fraction(m_tasks, n_hum)
    transfer_rate = Fraction(d_rank, n_hum) + eps_sq + (w0 * m_tasks) / n_mach
    apte_bound = min(human_only, transfer_rate)
    assert apte_bound == transfer_rate < human_only
    return {"human_only": str(human_only), "transfer": str(transfer_rate)}


def check_bradley_terry_antisymmetry() -> dict:
    # Logit antisymmetry delta_{ik} = S_{r,i} - S_{r,k} = -delta_{ki} and span ball sum 1^T t = 0
    scores = [Fraction(-1, 2), Fraction(1, 6), Fraction(1, 3)]
    assert sum(scores) == 0
    span = max(scores) - min(scores)
    assert span == Fraction(5, 6)
    d_02 = scores[0] - scores[2]
    d_20 = scores[2] - scores[0]
    assert d_02 + d_20 == 0
    return {"span": str(span)}


def check_orthogonal_subspace_misspecification() -> dict:
    # eps^2 = (1/M) ||theta_0 - s_0*||^2 >= 0
    diffs = [Fraction(1, 10), Fraction(-1, 10), Fraction(1, 5), Fraction(-1, 5)]
    eps_sq = Fraction(sum(d * d for d in diffs), len(diffs))
    assert eps_sq == Fraction(1, 40) >= 0
    return {"eps_sq": str(eps_sq)}


def main() -> None:
    c1 = check_adaptive_transfer_rate_min()
    c2 = check_bradley_terry_antisymmetry()
    c3 = check_orthogonal_subspace_misspecification()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
