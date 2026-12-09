"""Exact-Q verifier for arXiv:2612.11112 (ActionTTT clearance & step-loss reduction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_ttt_clearance(e0: Fraction, eta: Fraction, theta: Fraction, g: Fraction, dx: Fraction, dy: Fraction, r: Fraction) -> dict[str, str]:
    step = eta * theta * g
    e1 = e0 - step
    delta = e1 * e1 - e0 * e0
    factored = step * (step - 2 * e0)
    assert delta == factored
    if step >= 0 and step <= 2 * e0:
        assert delta <= 0
    dist_sq = dx * dx + dy * dy
    clear_gap = dist_sq - r * r
    return {
        "e1": str(e1),
        "delta": str(delta),
        "clear_gap": str(clear_gap),
        "collision_free": str(clear_gap >= 0),
    }


def main() -> None:
    cases = [
        (Fraction(6, 5), Fraction(1, 4), Fraction(2, 1), Fraction(1, 2), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1)),
        (Fraction(9, 4), Fraction(1, 3), Fraction(3, 2), Fraction(1, 1), Fraction(12, 5), Fraction(16, 5), Fraction(3, 1)),
        (Fraction(5, 2), Fraction(1, 5), Fraction(5, 2), Fraction(2, 1), Fraction(1, 2), Fraction(1, 2), Fraction(1, 1)),
    ]
    out = [check_ttt_clearance(*c) for c in cases]
    assert out[0]["delta"] == "-43/80" and out[0]["clear_gap"] == "0"
    assert out[1]["collision_free"] == "True" and out[2]["collision_free"] == "False"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
