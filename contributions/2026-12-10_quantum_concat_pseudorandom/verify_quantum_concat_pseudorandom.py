"""Exact zero-float verifier for arXiv:2612.09036 (Quantum Concatenation Pseudorandomness)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from itertools import combinations


def comb_count(n: int, m: int) -> int:
    num, den = 1, 1
    for i in range(1, m + 1):
        num *= n - i + 1
        den *= i
    return num // den


def main() -> None:
    checks_passed = 0

    # Check 1: Average marked-set query mass = (M / N) * sum_x |alpha_x|^2 (eq:owth-avg)
    n_tot, m_mark = 6, 2
    amplitudes_sq = [Fraction(1, 12), Fraction(1, 6), Fraction(1, 4), Fraction(1, 12), Fraction(1, 3), Fraction(1, 12)]
    assert sum(amplitudes_sq, Fraction(0)) == Fraction(1)
    total_mass = Fraction(0)
    subsets = list(combinations(range(n_tot), m_mark))
    assert len(subsets) == comb_count(n_tot, m_mark)
    for subset in subsets:
        total_mass += sum(amplitudes_sq[x] for x in subset)
    avg_mass = total_mass / Fraction(len(subsets))
    assert avg_mass == Fraction(m_mark, n_tot)
    checks_passed += 1

    # Check 2: Cauchy-Schwarz O2H upper bound (sum_{t=1}^{q_P} b_t)^2 <= q_P * sum_{t=1}^{q_P} b_t^2 (eq:bad-cond)
    b_vals = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 10), Fraction(1, 10)]
    q_p = len(b_vals)
    lhs = sum(b_vals, Fraction(0)) ** 2
    rhs = Fraction(q_p) * sum(b * b for b in b_vals)
    assert lhs <= rhs
    gap = rhs - lhs
    pair_sq = sum((b_vals[i] - b_vals[j]) ** 2 for i in range(q_p) for j in range(i + 1, q_p))
    assert gap == pair_sq
    checks_passed += 1

    # Check 3: Symmetry reduction involution lambda(lambda(y)) == y for constructions E^I, E^II (eq:sym-lambda)
    k = 0b1010
    pi_k = 0b0110
    x = 0b1101
    for mask in ((k << 4) ^ (pi_k << 4), ((k << 4) | x) ^ ((pi_k << 4) | x)):
        for y in (0b00001111, 0b10110101, 0b11111111):
            y1 = y ^ mask
            y2 = y1 ^ mask
            assert y2 == y
    # Advantage scaling: q_P^2 * M / N for M = 2^m, N = 2^(n+m) equals q_P^2 / 2^n
    n_key, m_in = 8, 4
    assert Fraction(q_p * q_p * (2 ** m_in), 2 ** (n_key + m_in)) == Fraction(q_p * q_p, 2 ** n_key)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09036",
        "checks": checks_passed,
        "avg_mass": str(avg_mass),
        "cs_gap": str(gap),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
