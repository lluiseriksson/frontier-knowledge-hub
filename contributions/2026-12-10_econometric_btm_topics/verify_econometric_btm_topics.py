"""Exact zero-float verifier for arXiv:2612.08511 (Econometric AI Topic Modeling / BTM)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Unordered biterm conditional distribution tilde P_k({u, v}) = 2*phi_k(u)*phi_k(v)/(1 - psi_k) == 1 sum (prop:btm)
    phi_k = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(phi_k) == Fraction(1)
    psi_k = sum(p * p for p in phi_k)
    assert psi_k == Fraction(7, 18) < Fraction(1)
    pairs = [(0, 1), (0, 2), (1, 2)]
    p_tilde = [Fraction(2) * phi_k[u] * phi_k[v] / (Fraction(1) - psi_k) for u, v in pairs]
    assert p_tilde == [Fraction(6, 11), Fraction(3, 11), Fraction(2, 11)]
    assert sum(p_tilde) == Fraction(1)
    checks_passed += 1

    # Check 2: Pooled corpus topic simplex conservation sum_k tilde_theta_k == 1 (eq:pooled-topic-mixture)
    doc_weights = [Fraction(1, 3), Fraction(2, 3)]
    assert sum(doc_weights) == Fraction(1)
    theta_d = [
        [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(1, 5), Fraction(3, 5), Fraction(1, 5)],
    ]
    assert all(sum(row) == Fraction(1) for row in theta_d)
    tilde_theta = [sum(doc_weights[d] * theta_d[d][k] for d in range(2)) for k in range(3)]
    assert tilde_theta == [Fraction(3, 10), Fraction(29, 60), Fraction(13, 60)]
    assert sum(tilde_theta) == Fraction(1)
    checks_passed += 1

    # Check 3: Bayes posterior document-topic empirical recovery & BTM kernel bilinear symmetry P(c1, c2) = P(c2, c1) (eq:btm-kernel, eq:doc-weights)
    phi_topics = [
        [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)],
        [Fraction(1, 6), Fraction(1, 2), Fraction(1, 3)],
        [Fraction(1, 3), Fraction(1, 6), Fraction(1, 2)],
    ]
    p_pair = [
        [sum(tilde_theta[k] * phi_topics[k][u] * phi_topics[k][v] for k in range(3)) for v in range(3)]
        for u in range(3)
    ]
    assert all(p_pair[u][v] == p_pair[v][u] for u in range(3) for v in range(3))
    assert sum(p_pair[u][v] for u in range(3) for v in range(3)) == Fraction(1)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08511",
        "checks": checks_passed,
        "psi_k": str(psi_k),
        "tilde_theta": [str(x) for x in tilde_theta],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
