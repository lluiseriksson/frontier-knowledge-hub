"""Exact-Q verifier for arXiv:2612.10641 (Stochastic Block Model block-pair counters & sharp BIC penalty)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_sbm_block_pair_conservation() -> dict:
    # eq:counters: N_{ab} = n_a n_b (a<b) and n_a(n_a-1)/2 (a=b); sum_{a<=b} N_{ab} = n*(n-1)/2
    block_sizes = [4, 5, 7]
    n = sum(block_sizes)
    total_pairs = 0
    for a in range(len(block_sizes)):
        na = block_sizes[a]
        total_pairs += na * (na - 1) // 2
        for b in range(a + 1, len(block_sizes)):
            total_pairs += na * block_sizes[b]
    assert total_pairs == n * (n - 1) // 2 == 120
    return {"n": n, "total_pairs": total_pairs}


def check_mle_frequency_bounds() -> dict:
    # eq:mle_explicit: P_hat_{ab} = O_{ab} / N_{ab} satisfies 0 <= P_hat <= 1
    n_pairs = [10, 20, 6]
    obs_edges = [3, 17, 0]
    freqs = []
    for o, m in zip(obs_edges, n_pairs):
        p = Fraction(o, m)
        assert Fraction(0) <= p <= Fraction(1)
        freqs.append(str(p))
    return {"mle_freqs": freqs}


def check_sharp_penalty_increment() -> dict:
    # thm:non_overestimation: pen(k, n) = sum_{i=1}^k (i*(i+2) + eps)*log n
    # Coefficient C(k) = sum_{i=1}^k i*(i+2) has increment (k+1)*(k+3)
    def pen_coeff(k: int) -> int:
        return sum(i * (i + 2) for i in range(1, k + 1))

    diffs = [pen_coeff(k + 1) - pen_coeff(k) for k in range(1, 6)]
    expected = [(k + 1) * (k + 3) for k in range(1, 6)]
    assert diffs == expected
    assert pen_coeff(4) == 1 * 3 + 2 * 4 + 3 * 5 + 4 * 6 == 50
    return {"pen_coeff_4": pen_coeff(4), "increments": diffs}


def main() -> None:
    c1 = check_sbm_block_pair_conservation()
    c2 = check_mle_frequency_bounds()
    c3 = check_sharp_penalty_increment()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
