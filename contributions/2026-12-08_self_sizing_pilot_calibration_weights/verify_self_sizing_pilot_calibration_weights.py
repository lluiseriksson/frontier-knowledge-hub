"""Zero-float exact-Q verifier for arXiv:2612.11341 (Pooled Subsampling Weights)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_unit(alpha: Fraction, beta: Fraction, r_i: Fraction, w_i: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    u = alpha * beta
    q_i = beta * (alpha + (Fraction(1) - alpha) * r_i)
    pi_i = (beta * (Fraction(1) - alpha) * r_i) / (Fraction(1) - u)
    # Exact inclusion law: P(A=1) + P(A=0) * P(B=1 | A=0) = u + (1-u)*pi_i == q_i
    assert u + (Fraction(1) - u) * pi_i == q_i
    g_i = w_i / u
    h_i = (Fraction(1) - w_i) / ((Fraction(1) - u) * pi_i)
    exp_weight = u * g_i + (Fraction(1) - u) * pi_i * h_i
    assert exp_weight == Fraction(1)
    return q_i, g_i, h_i


def main() -> None:
    cases = [
        (Fraction(1, 4), Fraction(2, 5), Fraction(1, 2), Fraction(1, 3)),
        (Fraction(1, 3), Fraction(3, 5), Fraction(1, 1), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 4), Fraction(0, 1)),
    ]
    digests = []
    for al, be, r_i, w_i in cases:
        q_i, g_i, h_i = check_unit(al, be, r_i, w_i)
        digests.append({
            "q": f"{q_i.numerator}/{q_i.denominator}",
            "g": f"{g_i.numerator}/{g_i.denominator}",
            "h": f"{h_i.numerator}/{h_i.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
