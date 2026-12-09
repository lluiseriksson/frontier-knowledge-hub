"""Exact-Q verifier for arXiv:2612.10987 (TRACE cosine anomaly score a_i in [0, 1])."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_trace_score(p: list[Fraction], bank: list[list[Fraction]]) -> dict[str, str]:
    assert sum(pi * pi for pi in p) == 1
    sims = []
    for q in bank:
        assert sum(qi * qi for qi in q) == 1 and len(q) == len(p)
        s = sum(pi * qi for pi, qi in zip(p, q))
        assert Fraction(-1, 1) <= s <= Fraction(1, 1)
        sims.append(s)
    max_s = max(sims)
    a_i = (Fraction(1, 1) - max_s) / 2
    assert Fraction(0, 1) <= a_i <= Fraction(1, 1)
    return {"max_s": str(max_s), "a_i": str(a_i), "n_bank": str(len(bank))}


def main() -> None:
    cases = [
        ([Fraction(3, 5), Fraction(4, 5)], [[Fraction(3, 5), Fraction(4, 5)], [Fraction(4, 5), Fraction(-3, 5)]]),
        ([Fraction(1, 1), Fraction(0, 1)], [[Fraction(-1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1)]]),
        ([Fraction(5, 13), Fraction(12, 13)], [[Fraction(12, 13), Fraction(5, 13)], [Fraction(0, 1), Fraction(1, 1)]]),
    ]
    out = [check_trace_score(*c) for c in cases]
    assert out[0]["a_i"] == "0" and out[1]["a_i"] == "1/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
