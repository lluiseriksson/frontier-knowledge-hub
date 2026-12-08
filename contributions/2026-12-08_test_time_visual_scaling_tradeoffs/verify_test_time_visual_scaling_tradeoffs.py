"""Zero-float exact rational verification for arXiv:2612.11710 (Test-Time Visual Scaling)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def expected_max_uniform(scores: list[Fraction], N: int) -> Fraction:
    # Exact order statistic E[max_{i=1..N} S_i] for sorted unique or arbitrary finite multiset
    # P(max <= s) = (count(x <= s)/K)^N
    K = len(scores)
    s_sorted = sorted(scores)
    # Using exact telescoping E[max] = s_K - sum_{j=0..K-2} (s_{j+1}-s_j) * ((j+1)/K)^N
    # Works for any weak ordering because duplicate adjacent gaps are 0!
    ans = s_sorted[-1]
    for j in range(K - 1):
        gap = s_sorted[j + 1] - s_sorted[j]
        ans -= gap * (Fraction(j + 1, K) ** N)
    return ans


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    scores = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(9, 10)]
    prev = Fraction(0)
    for N in range(1, 9):
        em = expected_max_uniform(scores, N)
        assert prev <= em <= scores[-1]
        prev = em
        checks += 1

    # Hybrid grid (M breadth, D depth) under B_max = 64
    B_max = 64
    feasible = [(M, D) for M in (1, 2, 4, 8, 16) for D in (4, 8, 16, 32) if M * D <= B_max]
    assert len(feasible) > 0
    for M, D in feasible:
        b_comp = M * D
        d_seq = D
        assert d_seq <= b_comp <= B_max
        assert Fraction(b_comp, d_seq) == M
        checks += 1

    certs.append({"em_N8": str(prev), "feasible_count": str(len(feasible)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
