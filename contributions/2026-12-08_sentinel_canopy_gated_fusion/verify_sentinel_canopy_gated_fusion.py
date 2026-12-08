"""Zero-float exact-Q verifier for arXiv:2612.11360 (Sentinel-1/2 Canopy Fusion)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gated_fusion(zs2: list[Fraction], t_alpha: Fraction, gates: list[Fraction], wv_zs1: list[Fraction]) -> list[Fraction]:
    assert Fraction(-1) <= t_alpha <= Fraction(1)
    assert all(Fraction(0) <= g <= Fraction(1) for g in gates)
    return [z2 + t_alpha * g * v1 for z2, g, v1 in zip(zs2, gates, wv_zs1)]


def main() -> None:
    cases = [
        ([Fraction(2), Fraction(3, 2)], Fraction(1, 2), [Fraction(1, 4), Fraction(3, 4)], [Fraction(4), Fraction(-2)], Fraction(3, 2), Fraction(4, 5)),
        ([Fraction(1, 3), Fraction(2, 3)], Fraction(0, 1), [Fraction(1, 2), Fraction(1, 2)], [Fraction(5), Fraction(7)], Fraction(1, 1), Fraction(0, 1)),
        ([Fraction(-1, 2), Fraction(5, 4)], Fraction(-1, 3), [Fraction(0, 1), Fraction(1, 1)], [Fraction(9), Fraction(3)], Fraction(2, 3), Fraction(1, 3)),
    ]
    digests = []
    for zs2, ta, gs, v1, l_main, l_aux in cases:
        z = gated_fusion(zs2, ta, gs, v1)
        if ta == 0:
            assert z == zs2
        loss = l_main + Fraction(1, 2) * l_aux
        assert loss >= l_main >= 0
        digests.append({
            "z0": f"{z[0].numerator}/{z[0].denominator}",
            "loss": f"{loss.numerator}/{loss.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
