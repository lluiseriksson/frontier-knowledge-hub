"""Exact-Q verifier for arXiv:2612.11107 (discrete hazard-survival telescoping)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_survival_horizon(hazards: list[Fraction], weights: list[Fraction], alt_hazards: list[Fraction]) -> dict[str, str]:
    assert sum(weights) == 1
    assert len(weights) == 2 and len(hazards) == len(alt_hazards)

    def rollout(hs: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
        s = [Fraction(1, 1)]
        p = []
        for h in hs:
            assert Fraction(0, 1) <= h <= Fraction(1, 1)
            p.append(s[-1] * h)
            s.append(s[-1] * (1 - h))
        assert sum(p) + s[-1] == 1
        for k in range(len(hs)):
            assert p[k] == s[k] - s[k + 1]
        return s, p

    s1, p1 = rollout(hazards)
    s2, p2 = rollout(alt_hazards)
    w1, w2 = weights
    p_mix = [w1 * a + w2 * b for a, b in zip(p1, p2)]
    s_mix = [w1 * a + w2 * b for a, b in zip(s1, s2)]
    assert sum(p_mix) + s_mix[-1] == 1
    return {
        "tail_surv_1": str(s1[-1]),
        "tail_surv_2": str(s2[-1]),
        "tail_surv_mix": str(s_mix[-1]),
        "pmf_sum_mix": str(sum(p_mix)),
    }


def main() -> None:
    cases = [
        ([Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)], [Fraction(2, 5), Fraction(3, 5)], [Fraction(1, 5), Fraction(1, 2), Fraction(1, 4)]),
        ([Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 3), Fraction(2, 3)]),
        ([Fraction(0, 1), Fraction(3, 4), Fraction(1, 1)], [Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]),
    ]
    out = [check_survival_horizon(*c) for c in cases]
    assert out[0]["tail_surv_1"] == "1/4" and out[0]["tail_surv_mix"] == "7/25"
    assert out[2]["tail_surv_1"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
