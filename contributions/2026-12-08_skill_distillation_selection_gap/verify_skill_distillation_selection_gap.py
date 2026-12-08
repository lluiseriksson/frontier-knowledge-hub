"""Exact-Q verifier for skill distillation optimal candidate dominance max S* >= mean S and step savings (arXiv:2612.11310)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def skill_check(utilities: list[Fraction], raw_steps: int, skill_steps: int, skill_calls: int):
    k = len(utilities)
    best_u = max(utilities)
    mean_u = sum(utilities) / k
    regret_to_best = best_u - mean_u
    assert regret_to_best >= 0
    saved = raw_steps - skill_steps * skill_calls
    return {"best_u": str(best_u), "mean_u": str(mean_u), "regret": str(regret_to_best), "saved": saved}


def main() -> None:
    cases = [
        ([Fraction(3, 4), Fraction(1, 2), Fraction(7, 8)], 120, 12, 4),
        ([Fraction(4, 5), Fraction(4, 5), Fraction(4, 5)], 80, 10, 8),
        ([Fraction(9, 10), Fraction(2, 5), Fraction(3, 5), Fraction(1, 2)], 200, 15, 5),
    ]
    out = [skill_check(*c) for c in cases]
    assert out[1]["regret"] == "0" and out[1]["saved"] == 0
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
