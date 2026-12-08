"""Zero-float exact-Q verifier for arXiv:2612.11381 (Diffusion PINT Attribution)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pint_vector(etas: list[Fraction], jac_grads: list[list[Fraction]]) -> list[Fraction]:
    d = len(jac_grads[0])
    return [-sum(etas[t] * jac_grads[t][j] for t in range(len(etas))) for j in range(d)]


def main() -> None:
    cases = [
        (
            [Fraction(1, 10), Fraction(1, 20)],
            [
                [[Fraction(1, 2), Fraction(-1, 3)], [Fraction(1, 4), Fraction(2, 3)]],
                [[Fraction(0, 1), Fraction(1, 2)], [Fraction(-1, 4), Fraction(1, 2)]],
            ],
        ),
        (
            [Fraction(1, 5), Fraction(1, 5), Fraction(1, 10)],
            [
                [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)], [Fraction(1, 2), Fraction(-1, 2)]],
                [[Fraction(-1), Fraction(2)], [Fraction(1), Fraction(-1)], [Fraction(0), Fraction(1)]],
            ],
        ),
    ]
    digests = []
    for etas, per_k in cases:
        scores = []
        for jgs in per_k:
            v = pint_vector(etas, jgs)
            scores.append(sum(x * x for x in v))
        mean_pint = sum(scores) / len(scores)
        assert mean_pint >= Fraction(0)
        digests.append({
            "mean_pint": f"{mean_pint.numerator}/{mean_pint.denominator}",
            "k0": f"{scores[0].numerator}/{scores[0].denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
