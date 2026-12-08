"""Exact-Q verifier for Gated Delta Rule two-form algebraic equivalence and residual contraction (arXiv:2612.11251)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gdr_check(alpha: Fraction, beta: Fraction, s_prev: Fraction, v: Fraction):
    form_a = alpha * s_prev * (1 - beta) + beta * v
    form_b = alpha * s_prev + beta * (v - alpha * s_prev)
    assert form_a == form_b
    err_before = v - alpha * s_prev
    err_after = v - form_a
    assert err_after == (1 - beta) * err_before
    return {"s_next": str(form_a), "err_before": str(err_before), "err_after": str(err_after)}


def main() -> None:
    cases = [
        (Fraction(9, 10), Fraction(1, 3), Fraction(5, 2), Fraction(4, 1)),
        (Fraction(1, 1), Fraction(1, 2), Fraction(-3, 4), Fraction(1, 4)),
        (Fraction(3, 5), Fraction(1, 1), Fraction(7, 2), Fraction(2, 3)),
    ]
    out = [gdr_check(*c) for c in cases]
    assert out[2]["err_after"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
