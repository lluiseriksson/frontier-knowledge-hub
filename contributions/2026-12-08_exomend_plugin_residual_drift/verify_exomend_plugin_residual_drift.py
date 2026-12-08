"""Zero-float exact-Q verifier for arXiv:2612.11406 (ExoMend Residual Correction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def exo_grad(p_g: Fraction, d_g: Fraction, b_bar: Fraction, pi_g: Fraction) -> Fraction:
    assert d_g > 0 and p_g >= 0 and pi_g >= 0 and b_bar >= 0
    return p_g / 2 + (b_bar / (2 * d_g)) * pi_g


def main() -> None:
    cases = [
        (
            [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)],
            [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
            [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)],
            Fraction(4, 1),
            Fraction(10, 1), Fraction(2, 1), Fraction(-1, 2),
        ),
        (
            [Fraction(2, 5), Fraction(3, 5)],
            [Fraction(1, 2), Fraction(3, 2)],
            [Fraction(3, 8), Fraction(5, 8)],
            Fraction(3, 2),
            Fraction(7, 3), Fraction(-1, 3), Fraction(1, 2),
        ),
        (
            [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)],
            [Fraction(4, 1), Fraction(2, 1), Fraction(4, 1)],
            [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
            Fraction(0, 1),
            Fraction(5, 1), Fraction(0, 1), Fraction(0, 1),
        ),
    ]
    digests = []
    for ps, ds, pis, bbar, f0, c0, u0 in cases:
        assert sum(ps) == Fraction(1)
        assert sum(pis) == Fraction(1)
        grads = [exo_grad(p, d, bbar, pi) for p, d, pi in zip(ps, ds, pis)]
        weighted = sum(d * g for d, g in zip(ds, grads))
        # sum_g D_g * (dL/dR_g) = (1/2) sum p_g D_g + Bbar / 2
        expected = Fraction(1, 2) * sum(p * d for p, d in zip(ps, ds)) + bbar / 2
        assert weighted == expected
        yhat = f0 + c0 + u0
        digests.append({
            "yhat": f"{yhat.numerator}/{yhat.denominator}",
            "weighted": f"{weighted.numerator}/{weighted.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
