"""Exact-Q verifier for arXiv:2612.10972 (CoSR stochastic rounding variance & Frechet-Hoeffding bounds)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_cosr_frechet(p: Fraction, q: Fraction, h: Fraction) -> dict[str, str]:
    assert Fraction(0, 1) <= p <= Fraction(1, 1) and Fraction(0, 1) <= q <= Fraction(1, 1)
    # Bernoulli SR variance: h^2 * p * (1 - p) <= h^2 / 4
    var_p = h * h * p * (1 - p)
    assert var_p <= (h * h) / 4
    # Frechet-Hoeffding covariance bounds: kappa_-(p,q) <= Cov(B_1, B_2) <= kappa_+(p,q)
    k_minus = max(Fraction(0, 1), p + q - 1) - p * q
    k_plus = min(p, q) - p * q
    assert k_minus <= 0 <= k_plus
    assert k_plus - k_minus == min(p, q) - max(Fraction(0, 1), p + q - 1) >= 0
    return {"var_p": str(var_p), "k_minus": str(k_minus), "k_plus": str(k_plus)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 2), Fraction(2, 1)),
        (Fraction(1, 4), Fraction(3, 4), Fraction(4, 1)),
        (Fraction(2, 3), Fraction(5, 6), Fraction(3, 2)),
    ]
    out = [check_cosr_frechet(*c) for c in cases]
    assert out[0]["var_p"] == "1" and out[0]["k_minus"] == "-1/4" and out[0]["k_plus"] == "1/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
