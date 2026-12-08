"""Zero-float exact-Q verifier for arXiv:2612.11286 (Silent Unpairing Optimism)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_selection(outcomes: list[list[Fraction]], probs: list[Fraction]) -> tuple[Fraction, Fraction, Fraction]:
    # outcomes[w][j] = D_j(w), w with prob probs[w], sum(probs)=1
    assert sum(probs) == Fraction(1) and all(p >= 0 for p in probs)
    m = len(outcomes[0])
    means = [sum(p * row[j] for p, row in zip(probs, outcomes)) for j in range(m)]
    max_mean = max(means)
    e_dj = Fraction(0)
    e_muj = Fraction(0)
    for p, row in zip(probs, outcomes):
        j_star = max(range(m), key=lambda j: row[j])
        e_dj += p * row[j_star]
        e_muj += p * means[j_star]
    opt = e_dj - e_muj
    assert opt >= max_mean - e_muj >= Fraction(0)
    return opt, max_mean - e_muj, e_dj


def main() -> None:
    cases = [
        ([[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)]], [Fraction(1, 2), Fraction(1, 2)]),
        ([[Fraction(1), Fraction(3), Fraction(0)], [Fraction(2), Fraction(-1), Fraction(3)], [Fraction(0), Fraction(1), Fraction(2)]], [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]),
        ([[Fraction(1), Fraction(1)], [Fraction(1), Fraction(1)]], [Fraction(1, 2), Fraction(1, 2)]),
    ]
    digests = []
    for outs, ps in cases:
        opt, lb, edj = check_selection(outs, ps)
        digests.append({"opt": f"{opt.numerator}/{opt.denominator}", "lb": f"{lb.numerator}/{lb.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
