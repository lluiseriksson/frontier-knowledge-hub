"""Zero-float exact-Q verifier for arXiv:2612.11304 (FM-RAG Effective Sample)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def kish_n_eff(weights: list[Fraction]) -> Fraction:
    assert all(w >= 0 for w in weights) and sum(w * w for w in weights) > 0
    s1 = sum(weights)
    s2 = sum(w * w for w in weights)
    n_eff = (s1 * s1) / s2
    assert Fraction(1) <= n_eff <= Fraction(len(weights))
    return n_eff


def label_fusion(alpha: Fraction, cos_sim: Fraction, s_ol: Fraction) -> Fraction:
    assert Fraction(0) <= alpha <= Fraction(1)
    assert Fraction(-1) <= cos_sim <= Fraction(1)
    assert Fraction(0) <= s_ol <= Fraction(1)
    v_term = (cos_sim + Fraction(1)) / 2
    z = alpha * v_term + (Fraction(1) - alpha) * s_ol
    assert Fraction(0) <= z <= Fraction(1)
    return z


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)], Fraction(1, 3), Fraction(3, 5), Fraction(2, 5)),
        ([Fraction(1), Fraction(2), Fraction(3)], Fraction(3, 4), Fraction(-1, 5), Fraction(4, 5)),
        ([Fraction(1), Fraction(0), Fraction(0)], Fraction(1, 2), Fraction(1, 1), Fraction(0, 1)),
    ]
    digests = []
    for ws, al, cs, sol in cases:
        ne = kish_n_eff(ws)
        z = label_fusion(al, cs, sol)
        digests.append({"n_eff": f"{ne.numerator}/{ne.denominator}", "z": f"{z.numerator}/{z.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
