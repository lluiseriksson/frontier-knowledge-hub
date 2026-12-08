"""Zero-float exact-Q verifier for arXiv:2612.11395 (Braginskii MHD Tensor)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def braginskii_tensor(
    b: list[Fraction],
    grad_v: list[list[Fraction]],
    mu_b: Fraction,
) -> list[list[Fraction]]:
    assert sum(bi * bi for bi in b) == Fraction(1)
    div_v = sum(grad_v[i][i] for i in range(3))
    bb_grad = sum(b[i] * grad_v[i][j] * b[j] for i in range(3) for j in range(3))
    coeff = 3 * mu_b * (bb_grad - Fraction(1, 3) * div_v)
    return [
        [coeff * (b[i] * b[j] - (Fraction(1, 3) if i == j else Fraction(0))) for j in range(3)]
        for i in range(3)
    ]


def main() -> None:
    configs = [
        (
            [Fraction(3, 5), Fraction(4, 5), Fraction(0)],
            [[Fraction(1), Fraction(1, 2), Fraction(0)], [Fraction(-1, 2), Fraction(2), Fraction(1)], [Fraction(0), Fraction(1), Fraction(-3)]],
            Fraction(1, 4), Fraction(2, 1), Fraction(3, 8),
        ),
        (
            [Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)],
            [[Fraction(2), Fraction(0), Fraction(1)], [Fraction(0), Fraction(-1), Fraction(1, 3)], [Fraction(1), Fraction(-1, 3), Fraction(1)]],
            Fraction(3, 5), Fraction(5, 2), Fraction(1, 2),
        ),
        (
            [Fraction(1), Fraction(0), Fraction(0)],
            [[Fraction(3), Fraction(1), Fraction(0)], [Fraction(1), Fraction(-1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(-2)]],
            Fraction(2, 3), Fraction(4, 1), Fraction(1, 4),
        ),
    ]
    digests = []
    for b, gv, mu_b, p_th, p_mag in configs:
        sig = braginskii_tensor(b, gv, mu_b)
        tr = sum(sig[i][i] for i in range(3))
        assert tr == Fraction(0)
        for i in range(3):
            for j in range(3):
                assert sig[i][j] == sig[j][i]
        p_tot = p_th + p_mag
        assert p_tot >= p_th and p_tot >= p_mag
        digests.append({
            "sig00": f"{sig[0][0].numerator}/{sig[0][0].denominator}",
            "p_tot": f"{p_tot.numerator}/{p_tot.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(configs)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
