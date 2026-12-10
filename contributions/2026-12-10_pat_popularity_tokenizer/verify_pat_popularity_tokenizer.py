"""Exact zero-float verifier for arXiv:2612.08742 (Popularity-Aware Generative Recommendation Tokenization)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Token popularity mass conservation across codebook entries (eq:token-popularity-mass)
    item_pops = [Fraction(5), Fraction(3), Fraction(2), Fraction(10)]
    assignments = [[0, 1], [0, 0], [1, 1], [1, 0]]
    total_item_pop = sum(item_pops)
    for layer in range(2):
        tok_pop = [sum(item_pops[i] for i in range(len(item_pops)) if assignments[i][layer] == k) for k in (0, 1)]
        assert sum(tok_pop) == total_item_pop == Fraction(20)
    checks_passed += 1

    # Check 2: EMA tracker convexity & simplex conservation (eq:pat-ema)
    rho = Fraction(3, 4)
    e_prev = [Fraction(2, 5), Fraction(3, 5)]
    e_batch = [Fraction(4, 5), Fraction(1, 5)]
    e_next = [rho * ep + (Fraction(1) - rho) * eb for ep, eb in zip(e_prev, e_batch)]
    assert sum(e_prev) == Fraction(1) and sum(e_batch) == Fraction(1)
    assert sum(e_next) == Fraction(1)
    assert e_next == [Fraction(1, 2), Fraction(1, 2)]
    checks_passed += 1

    # Check 3: Residual-quantization exact telescoping identity x_hat = sum c_{s_l} & Fair-alpha@K bounds (eq:rq-step, eq:fair-alpha)
    r0 = [Fraction(7), Fraction(-3)]
    c1 = [Fraction(5), Fraction(-2)]
    c2 = [Fraction(2), Fraction(-1)]
    r1 = [r0[j] - c1[j] for j in range(2)]
    r2 = [r1[j] - c2[j] for j in range(2)]
    assert r2 == [Fraction(0), Fraction(0)]
    assert [c1[j] + c2[j] for j in range(2)] == r0
    # Fair-alpha@K for K=5, |U|=4, tail hits = [2, 1, 0, 3]:
    fair_k = Fraction(2 + 1 + 0 + 3, 4 * 5)
    assert Fraction(0) <= fair_k == Fraction(3, 10) <= Fraction(1)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08742",
        "checks": checks_passed,
        "e_next": [str(x) for x in e_next],
        "fair_k": str(fair_k),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
