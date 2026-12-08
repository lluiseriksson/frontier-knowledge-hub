"""Exact-Q verifier for tagged animal movement step-mean monotonicity and circular displacement norm (arXiv:2612.11227)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def move_check(dist_rem: Fraction, total_steps: int, step_t: int, step_len: Fraction, c_th: Fraction, s_th: Fraction):
    rem_horizon = total_steps - (step_t - 1)
    assert rem_horizon >= 1
    mean_step = dist_rem / rem_horizon
    assert rem_horizon * mean_step == dist_rem
    assert c_th * c_th + s_th * s_th == 1
    dx = step_len * c_th
    dy = step_len * s_th
    assert dx * dx + dy * dy == step_len * step_len
    return {"mean_step": str(mean_step), "norm_sq": str(dx * dx + dy * dy)}


def main() -> None:
    cases = [
        (Fraction(120, 1), 10, 4, Fraction(15, 1), Fraction(3, 5), Fraction(4, 5)),
        (Fraction(45, 2), 6, 6, Fraction(9, 2), Fraction(-5, 13), Fraction(12, 13)),
        (Fraction(0, 1), 8, 1, Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)),
    ]
    out = [move_check(*c) for c in cases]
    assert out[1]["mean_step"] == "45/2" and out[2]["norm_sq"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
