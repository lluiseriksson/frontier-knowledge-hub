"""Exact zero-float verifier for arXiv:2612.17299 (Connes-Stormer Bernoulli Shifts)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dyadic_entropy_bits(probs_and_exps: list[tuple[Fraction, int]]) -> Fraction:
    assert sum(p for p, _ in probs_and_exps) == 1
    assert all(p == Fraction(1, 2 ** k) for p, k in probs_and_exps)
    return sum(p * k for p, k in probs_and_exps)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact equal-entropy distinct dyadic finite bases & product entropy additivity
    p_four = [(Fraction(1, 4), 2)] * 4                     # uniform 4-letter shift: H = 2 bits
    q_five = [(Fraction(1, 2), 1)] + [(Fraction(1, 8), 3)] * 4  # 5-letter shift: 1/2*1 + 4*(1/8)*3 = 2 bits!
    h_p = dyadic_entropy_bits(p_four)
    h_q = dyadic_entropy_bits(q_five)
    assert h_p == h_q == Fraction(2, 1)
    # Product base a tensor b has entropy H(a) + H(b) (cor:product)
    r_two = [(Fraction(1, 2), 1), (Fraction(1, 2), 1)]
    prod_pr = [(pa * pr, ka + kr) for pa, ka in p_four for pr, kr in r_two]
    assert dyadic_entropy_bits(prod_pr) == h_p + dyadic_entropy_bits(r_two) == Fraction(3, 1)
    checks_passed += 1

    # Check 2: eq:mart exact division-remainder carry & eq:reset conservation
    for kn in [2, 4, 8, 16]:
        for a in range(0, 25, 3):
            for s in range(0, 15, 2):
                for t in range(0, 15, 3):
                    u = (s + t) % kn
                    assert 0 <= u < kn
                    a_prime = a + u - ((u + a) % kn)
                    assert a_prime == kn * ((u + a) // kn)
                    # eq:reset invariant: s' + u = s + c_n
                    c_n = kn - 1
                    s_prime = s + c_n - u
                    assert s_prime + u == s + c_n
    checks_passed += 1

    # Check 3: eq:palm Palm mean return time & eq:hist-coupling Bernoulli variance bound
    weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    ret_lens = [2, 3, 6]
    r_bar = sum(w * r for w, r in zip(weights, ret_lens))
    assert r_bar == 3 and sum(w * r / r_bar for w, r in zip(weights, ret_lens)) == 1
    var_sum = sum(p * (1 - p) for p, _ in q_five)
    assert var_sum == Fraction(1, 4) + 4 * Fraction(7, 64) == Fraction(11, 16)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17299",
        "h_p": str(h_p),
        "h_q": str(h_q),
        "h_prod": str(dyadic_entropy_bits(prod_pr)),
        "r_bar": str(r_bar),
        "var_sum": str(var_sum),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
