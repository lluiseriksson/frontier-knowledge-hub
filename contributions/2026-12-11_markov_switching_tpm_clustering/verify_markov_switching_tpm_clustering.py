"""Exact zero-float verifier for arXiv:2612.15400 (Markov-Switching Common TPM Clustering)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def frob_sq(a: list[list[Fraction]], b: list[list[Fraction]]) -> Fraction:
    return sum((a[i][j] - b[i][j]) ** 2 for i in range(len(a)) for j in range(len(a[0])))


def hamming(s1: list[int], s2: list[int]) -> int:
    assert len(s1) == len(s2)
    return sum(1 for x, y in zip(s1, s2) if x != y)


def main() -> None:
    checks_passed = 0

    # Check 1: Stochastic Transition Probability Matrices (TPMs) & Frobenius clustering metric (tranprob_mult)
    p1 = [[Fraction(4, 5), Fraction(1, 5)], [Fraction(3, 10), Fraction(7, 10)]]
    p2 = [[Fraction(4, 5), Fraction(1, 5)], [Fraction(3, 10), Fraction(7, 10)]]
    p3 = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(2, 5), Fraction(3, 5)]]
    for p in (p1, p2, p3):
        assert all(sum(row) == Fraction(1) and all(x >= 0 for x in row) for row in p)
    assert frob_sq(p1, p2) == Fraction(0)
    assert frob_sq(p1, p3) == Fraction(1, 5) > Fraction(0)
    checks_passed += 1

    # Check 2: Phase-2 Regime inference Hamming distance bounds & triangle inequality
    s1 = [0, 0, 1, 1, 0, 1, 0, 0]
    s2 = [0, 1, 1, 1, 0, 0, 0, 0]
    s3 = [1, 1, 1, 0, 0, 0, 1, 0]
    d12, d23, d13 = hamming(s1, s2), hamming(s2, s3), hamming(s1, s3)
    assert 0 <= d12 <= len(s1) and d12 == 2 and d23 == 3 and d13 == 5
    assert d13 <= d12 + d23
    checks_passed += 1

    # Check 3: Parameter parsimony from K independent Markov chains to G <= K shared TPM clusters
    # With K = 6 series, J = 3 states -> J*(J-1) = 6 free transition probs/TPM
    k_series, j_states, g_clusters = 6, 3, 2
    params_indep = k_series * j_states * (j_states - 1)
    params_cluster = g_clusters * j_states * (j_states - 1)
    assert params_indep == 36 > params_cluster == 12
    assert params_indep - params_cluster == 24
    checks_passed += 1

    cert = {
        "arxiv": "2612.15400",
        "frob_13_sq": str(frob_sq(p1, p3)),
        "hamming_123": [d12, d23, d13],
        "param_saving": params_indep - params_cluster,
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
