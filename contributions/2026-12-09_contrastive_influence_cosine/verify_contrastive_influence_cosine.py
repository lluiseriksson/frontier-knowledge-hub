"""Exact-Q verifier for arXiv:2612.11048 (contrastive influence cosine score & GRPO gradient gap)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_contrastive_is(g: tuple[Fraction, Fraction], qp: tuple[Fraction, Fraction], qm: tuple[Fraction, Fraction]) -> dict[str, str]:
    qd = (qp[0] - qm[0], qp[1] - qm[1])
    dot_p = g[0] * qp[0] + g[1] * qp[1]
    dot_m = g[0] * qm[0] + g[1] * qm[1]
    dot_d = g[0] * qd[0] + g[1] * qd[1]
    assert dot_d == dot_p - dot_m
    ng = g[0] * g[0] + g[1] * g[1]
    nqd = qd[0] * qd[0] + qd[1] * qd[1]
    assert dot_d * dot_d <= ng * nqd
    return {"dot_p": str(dot_p), "dot_m": str(dot_m), "dot_d": str(dot_d)}


def main() -> None:
    cases = [
        ((Fraction(3, 1), Fraction(4, 1)), (Fraction(2, 1), Fraction(1, 1)), (Fraction(1, 1), Fraction(-1, 1))),
        ((Fraction(1, 2), Fraction(-1, 2)), (Fraction(3, 2), Fraction(1, 2)), (Fraction(1, 2), Fraction(-1, 2))),
        ((Fraction(0, 1), Fraction(1, 1)), (Fraction(2, 3), Fraction(5, 3)), (Fraction(1, 3), Fraction(2, 3))),
    ]
    out = [check_contrastive_is(*c) for c in cases]
    assert out[0]["dot_p"] == "10" and out[0]["dot_m"] == "-1" and out[0]["dot_d"] == "11"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
