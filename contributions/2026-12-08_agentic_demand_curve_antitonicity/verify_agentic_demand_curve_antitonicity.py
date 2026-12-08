"""Exact-Q verifier for LLM agentic demand curves weak law of demand (p2 - p1)(q2 - q1) <= 0 and revenue split (arXiv:2612.11150)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def demand_curve_check(prices: list[Fraction], quantities: list[Fraction]):
    assert len(prices) == len(quantities) >= 2
    assert all(prices[i] <= prices[i + 1] for i in range(len(prices) - 1))
    law_ok = all((prices[i + 1] - prices[i]) * (quantities[i + 1] - quantities[i]) <= 0 for i in range(len(prices) - 1))
    assert law_ok
    rev0 = prices[0] * quantities[0]
    rev1 = prices[-1] * quantities[-1]
    assert rev1 - rev0 == (prices[-1] - prices[0]) * quantities[-1] + prices[0] * (quantities[-1] - quantities[0])
    return {"rev0": str(rev0), "rev_end": str(rev1), "law_ok": int(law_ok)}


def main() -> None:
    cases = [
        ([Fraction(1), Fraction(2), Fraction(4)], [Fraction(10), Fraction(8), Fraction(3)]),
        ([Fraction(5, 2), Fraction(5, 2)], [Fraction(4), Fraction(4)]),
        ([Fraction(2), Fraction(3), Fraction(5)], [Fraction(9), Fraction(9), Fraction(6)]),
    ]
    out = [demand_curve_check(*c) for c in cases]
    assert all(row["law_ok"] == 1 for row in out) and out[0]["rev_end"] == "12"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
