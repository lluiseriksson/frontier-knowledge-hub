"""Exact-Q verifier for Landau-gauge transverse projector P^2 = P and orthogonality q . P(v) = 0 (arXiv:2612.11234)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def proj_check(q: list[Fraction], v: list[Fraction]):
    q2 = dot(q, q)
    assert q2 > 0
    qv = dot(q, v)
    pv = [vi - (qv / q2) * qi for qi, vi in zip(q, v)]
    assert dot(q, pv) == 0
    qpv = dot(q, pv)
    ppv = [pvi - (qpv / q2) * qi for qi, pvi in zip(q, pv)]
    assert ppv == pv
    assert dot(pv, pv) + (qv * qv) / q2 == dot(v, v)
    return {"q2": str(q2), "pv_sq": str(dot(pv, pv)), "v_sq": str(dot(v, v))}


def main() -> None:
    cases = [
        ([Fraction(1), Fraction(2), Fraction(2)], [Fraction(3), Fraction(-1), Fraction(4)]),
        ([Fraction(0), Fraction(3), Fraction(4)], [Fraction(5), Fraction(6), Fraction(8)]),
        ([Fraction(1), Fraction(1), Fraction(-1), Fraction(2)], [Fraction(2), Fraction(0), Fraction(1), Fraction(3)]),
    ]
    out = [proj_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
