"""Zero-float exact-Q verifier for arXiv:2612.11385 (Introspective Entropy Descent)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def entropy_alignment(tau: Fraction, g_norm2: Fraction) -> Fraction:
    assert tau >= Fraction(1) and g_norm2 >= Fraction(0)
    return (tau - Fraction(1)) * g_norm2


def lipschitz_descent(eta: Fraction, align: Fraction, lip: Fraction, v_norm2: Fraction) -> Fraction:
    # Descent guarantee: eta * align - (L / 2) * eta^2 * v_norm2 >= 0 for eta in [0, 2*align / (L*v_norm2)]
    return eta * align - Fraction(1, 2) * lip * eta * eta * v_norm2


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(3, 4), Fraction(2, 1), Fraction(1, 1)),
        (Fraction(5, 2), Fraction(1, 2), Fraction(3, 2), Fraction(4, 5)),
        (Fraction(4, 1), Fraction(2, 3), Fraction(1, 1), Fraction(3, 2)),
    ]
    digests = []
    for tau, gn2, lip, vn2 in cases:
        a = entropy_alignment(tau, gn2)
        eta_max = (2 * a) / (lip * vn2)
        eta_half = eta_max / 2
        gain = lipschitz_descent(eta_half, a, lip, vn2)
        assert gain > 0
        assert lipschitz_descent(eta_max, a, lip, vn2) == Fraction(0)
        digests.append({
            "align": f"{a.numerator}/{a.denominator}",
            "gain": f"{gain.numerator}/{gain.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
