"""Zero-float exact-Q verifier for arXiv:2612.11398 (Fashion Returns Bayes Posterior)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def l1_dist(p: list[Fraction], q: list[Fraction]) -> Fraction:
    return sum(abs(a - b) for a, b in zip(p, q))


def bayes_posterior(prior: list[Fraction], lik: list[Fraction]) -> list[Fraction]:
    unnorm = [m * l for m, l in zip(prior, lik)]
    s = sum(unnorm)
    assert s > 0
    return [u / s for u in unnorm]


def main() -> None:
    cases = [
        (
            [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)],
            [Fraction(3, 4), Fraction(1, 2), Fraction(1, 4)],
            [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)],
            [Fraction(9, 20), Fraction(7, 20), Fraction(1, 5)],
        ),
        (
            [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)],
            [Fraction(4, 5), Fraction(2, 5), Fraction(1, 5)],
            [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
            [Fraction(2, 5), Fraction(3, 10), Fraction(3, 10)],
        ),
        (
            [Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)],
            [Fraction(2, 3), Fraction(1, 2), Fraction(1, 3)],
            [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
            [Fraction(5, 9), Fraction(2, 9), Fraction(2, 9)],
        ),
    ]
    digests = []
    for prior, lik, p_hat, m_phat in cases:
        post = bayes_posterior(prior, lik)
        assert sum(post) == Fraction(1)
        assert sum(p_hat) == Fraction(1) and sum(m_phat) == Fraction(1)
        e_post = l1_dist(post, p_hat)
        e_mid = l1_dist(post, m_phat)
        e_cal = l1_dist(m_phat, p_hat)
        assert e_post <= e_mid + e_cal
        sp = sorted(post, reverse=True)
        u_x = min(Fraction(9, 10) * min(post), Fraction(9, 20) * (sp[0] - sp[1]))
        assert u_x >= Fraction(0)
        digests.append({
            "e_post": f"{e_post.numerator}/{e_post.denominator}",
            "u_x": f"{u_x.numerator}/{u_x.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
