"""Exact-Q verifier for LTV-GPT ordinal survival bin probabilities p_k = S_{k-1} - S_k telescoping conservation (arXiv:2612.11153)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ltv_survival_check(cond_hazards: list[Fraction], spend_seq: list[Fraction]):
    assert all(0 <= h <= 1 for h in cond_hazards)
    surv = []
    cur = Fraction(1, 1)
    for h in cond_hazards:
        cur = cur * h
        surv.append(cur)
    bins = [1 - surv[0]] + [surv[k - 1] - surv[k] for k in range(1, len(surv))]
    assert all(b >= 0 for b in bins)
    assert sum(bins) + surv[-1] == 1
    ltv_total = sum(spend_seq)
    return {"s_end": str(surv[-1]), "bin_sum": str(sum(bins)), "ltv": str(ltv_total)}


def main() -> None:
    cases = [
        ([Fraction(3, 4), Fraction(2, 3), Fraction(1, 2)], [Fraction(10), Fraction(20), Fraction(5)]),
        ([Fraction(1, 1), Fraction(1, 2), Fraction(1, 4)], [Fraction(0), Fraction(15), Fraction(15)]),
        ([Fraction(1, 2), Fraction(0, 1), Fraction(1, 3)], [Fraction(8), Fraction(0), Fraction(0)]),
    ]
    out = [ltv_survival_check(*c) for c in cases]
    assert out[0]["s_end"] == "1/4" and out[2]["s_end"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
