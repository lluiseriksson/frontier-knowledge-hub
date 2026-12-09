"""Exact-Q verifier for arXiv:2612.11056 (GloSAR normalized relative spectral change S_rel)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_sar_change(s1: list[Fraction], s2: list[Fraction], eps: Fraction) -> dict[str, str]:
    assert len(s1) == len(s2) >= 2 and eps > 0
    s_rel = [abs(a - b) / (abs(a) + abs(b) + eps) for a, b in zip(s1, s2)]
    for a, b, r in zip(s1, s2, s_rel):
        assert Fraction(0, 1) <= r < Fraction(1, 1)
        # Symmetry under temporal swap t=1 <-> t=2
        assert abs(b - a) / (abs(b) + abs(a) + eps) == r
        # Strict numerator-denominator gap >= eps
        assert (abs(a) + abs(b) + eps) - abs(a - b) >= eps
    return {"s_rel_0": str(s_rel[0]), "s_rel_1": str(s_rel[1]), "mean_rel": str(sum(s_rel) / len(s_rel))}


def main() -> None:
    cases = [
        ([Fraction(3, 2), Fraction(0, 1)], [Fraction(1, 2), Fraction(2, 1)], Fraction(1, 2)),
        ([Fraction(4, 1), Fraction(-3, 2)], [Fraction(4, 1), Fraction(3, 2)], Fraction(1, 4)),
        ([Fraction(5, 4), Fraction(1, 3)], [Fraction(1, 4), Fraction(2, 3)], Fraction(1, 1)),
    ]
    out = [check_sar_change(*c) for c in cases]
    assert out[0]["s_rel_0"] == "2/5" and out[0]["s_rel_1"] == "4/5"
    assert out[1]["s_rel_0"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
