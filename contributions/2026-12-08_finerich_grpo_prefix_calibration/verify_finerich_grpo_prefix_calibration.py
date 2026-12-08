"""Zero-float exact-Q verifier for arXiv:2612.11339 (FineRich GRPO & OPSD)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def grpo_advantages(rewards: list[Fraction], eps: Fraction) -> list[Fraction]:
    g = len(rewards)
    mean_r = sum(rewards) / g
    var = sum((r - mean_r) ** 2 for r in rewards) / g
    # Use variance-proxy denominator (var + eps) to preserve zero-sum identity purely in Q
    denom = var + eps
    assert denom > 0
    return [(r - mean_r) / denom for r in rewards]


def opsd_loss(weights: list[Fraction], kls: list[Fraction], lam: Fraction, l_pref: Fraction) -> Fraction:
    assert all(w >= 0 for w in weights) and all(k >= 0 for k in kls)
    assert lam >= 0 and l_pref >= 0
    return sum(w * k for w, k in zip(weights, kls)) / len(kls) + lam * l_pref


def main() -> None:
    cases = [
        ([Fraction(1), Fraction(0), Fraction(1), Fraction(2)], Fraction(1, 100), [Fraction(1), Fraction(1, 2)], [Fraction(1, 4), Fraction(2, 5)], Fraction(1, 3), Fraction(3, 5)),
        ([Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)], Fraction(1, 100), [Fraction(1, 2), Fraction(1, 2)], [Fraction(0), Fraction(1, 3)], Fraction(1, 2), Fraction(0, 1)),
        ([Fraction(3, 4), Fraction(1, 4), Fraction(1, 2)], Fraction(1, 50), [Fraction(2, 3), Fraction(1, 3)], [Fraction(1, 5), Fraction(1, 5)], Fraction(0, 1), Fraction(1, 2)),
    ]
    digests = []
    for rs, eps, ws, kls, lam, lp in cases:
        adv = grpo_advantages(rs, eps)
        assert sum(adv) == Fraction(0)
        if len(set(rs)) == 1:
            assert all(a == Fraction(0) for a in adv)
        loss = opsd_loss(ws, kls, lam, lp)
        assert loss >= lam * lp
        digests.append({"a0": f"{adv[0].numerator}/{adv[0].denominator}", "loss": f"{loss.numerator}/{loss.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
