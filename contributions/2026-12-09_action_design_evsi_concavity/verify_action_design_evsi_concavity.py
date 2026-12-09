"""Exact-Q verifier for arXiv:2612.11038 (Bayes action risk concavity & EVSI nonnegativity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_efl_eur(p_y: Fraction, loss_m0: list[Fraction], loss_m1: list[Fraction]) -> dict[str, str]:
    # 2 actions, 2 outcomes (y=0 w.p. p_y, y=1 w.p. 1-p_y), expected action loss
    assert Fraction(0, 1) <= p_y <= Fraction(1, 1) and len(loss_m0) == 2 and len(loss_m1) == 2
    prior_risk = min(
        p_y * loss_m0[0] + (1 - p_y) * loss_m1[0],
        p_y * loss_m0[1] + (1 - p_y) * loss_m1[1],
    )
    post_risk = p_y * min(loss_m0[0], loss_m0[1]) + (1 - p_y) * min(loss_m1[0], loss_m1[1])
    evsi_action = prior_risk - post_risk
    assert evsi_action >= 0 and post_risk <= prior_risk
    return {
        "prior_risk": str(prior_risk),
        "post_risk": str(post_risk),
        "evsi_action": str(evsi_action),
    }


def main() -> None:
    cases = [
        (Fraction(1, 2), [Fraction(0, 1), Fraction(4, 1)], [Fraction(4, 1), Fraction(0, 1)]),
        (Fraction(1, 3), [Fraction(1, 1), Fraction(2, 1)], [Fraction(1, 1), Fraction(3, 1)]),
        (Fraction(3, 4), [Fraction(2, 1), Fraction(5, 1)], [Fraction(3, 1), Fraction(1, 1)]),
    ]
    out = [check_efl_eur(*c) for c in cases]
    assert out[0]["prior_risk"] == "2" and out[0]["post_risk"] == "0" and out[0]["evsi_action"] == "2"
    assert out[1]["evsi_action"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
