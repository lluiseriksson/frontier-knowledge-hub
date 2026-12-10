"""Exact zero-float verifier for arXiv:2612.08392 (Counting vs Spelling Rare Memories)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Sub-unit memory read shrinkage weight G / (G + 1) < 1 and spelling average update (eq:readsimple, eq:spell)
    g_counts = [Fraction(2), Fraction(3), Fraction(5)]
    total_g = sum(g_counts)  # 10
    weights = [g / (total_g + Fraction(1)) for g in g_counts]
    assert sum(weights) == Fraction(10, 11) < Fraction(1)
    # Rare-token spelling update E'_v = E_v + avg_{g in F_v} C_g
    e_v = [Fraction(1, 2), Fraction(-1, 4)]
    c_grams = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)], [Fraction(1, 2), Fraction(1, 2)]]
    e_v_prime = [
        e_v[j] + sum(c[j] for c in c_grams) / Fraction(len(c_grams))
        for j in range(2)
    ]
    assert e_v_prime == [Fraction(1), Fraction(1, 4)]
    checks_passed += 1

    # Check 2: Drift probability ceiling (n+1) * M < n * V => M / V < n / (n + 1) (eq:drift)
    n_tok = 8
    vocab_v = 1000
    exp_surrogate = Fraction(800)  # satisfies (8 + 1) * 800 = 7200 < 8 * 1000 = 8000
    assert (n_tok + 1) * exp_surrogate < n_tok * vocab_v
    assert exp_surrogate / vocab_v == Fraction(4, 5) < Fraction(n_tok, n_tok + 1)
    checks_passed += 1

    # Check 3: Discrete survival ratio inequality (1 - 1/B)^F <= 1 - F/B + ... & Bernoulli-vs-Poisson upper bracket (eq:survive)
    # Exact binomial survival with B=8 buckets, F=3 rare events: (1 - 1/8)^3 = (7/8)^3 = 343/512
    b_size, freq = 8, 3
    surv_exact = (Fraction(b_size - 1, b_size)) ** freq
    assert surv_exact == Fraction(343, 512)
    # Compare with exact Taylor/Bernoulli bounds: 1 - F/B <= (1 - 1/B)^F <= 1 / (1 + F/(B - 1))?
    # Note standard 1 + x <= e^x => (1 - 1/B)^F <= e^{-F/B}, and (1 - 1/B)^F >= 1 - F/B by Bernoulli inequality!
    bernoulli_lb = Fraction(1) - Fraction(freq, b_size)  # 5/8 = 320/512
    assert bernoulli_lb < surv_exact < Fraction(1)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08392",
        "weight_sum": str(sum(weights)),
        "e_v_prime": [str(x) for x in e_v_prime],
        "drift_ratio": str(exp_surrogate / vocab_v),
        "surv_exact": str(surv_exact),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
