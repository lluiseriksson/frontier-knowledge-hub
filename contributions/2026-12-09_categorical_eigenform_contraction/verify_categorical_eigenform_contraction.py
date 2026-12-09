"""Exact-Q verifier for arXiv:2612.11091 (eigenform pullback Lyapunov contraction & horizon)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_eigenform_horizon(v0: Fraction, gamma: Fraction, delta: Fraction, r_bound: Fraction) -> dict[str, str]:
    assert gamma > delta >= 0 and v0 >= 0
    margin = gamma - delta
    assert margin > 0
    # Defect-perturbed trajectory bound v_{t+1} <= max(0, v_t - gamma) + delta
    v = v0
    steps_to_r = 0 if v <= r_bound else None
    for t in range(1, 200):
        v = max(Fraction(0, 1), v - gamma) + delta
        if steps_to_r is None and v <= r_bound:
            steps_to_r = t
            break
    # Ceiling bound from thm:p7-eigenform: k(delta) <= ceil(max(0, R_init - delta) / (gamma - delta))
    num = max(Fraction(0, 1), v0 - r_bound)
    ceil_k = 0 if num == 0 else (num.numerator * margin.denominator + (margin.numerator * num.denominator) - 1) // (margin.numerator * num.denominator)
    assert steps_to_r is not None and steps_to_r <= ceil_k + 1
    return {
        "margin": str(margin),
        "steps_to_r": str(steps_to_r),
        "ceil_k": str(ceil_k),
        "final_v": str(v),
    }


def main() -> None:
    cases = [
        (Fraction(10, 1), Fraction(3, 1), Fraction(1, 1), Fraction(2, 1)),
        (Fraction(7, 2), Fraction(5, 4), Fraction(1, 4), Fraction(1, 2)),
        (Fraction(1, 1), Fraction(2, 1), Fraction(1, 2), Fraction(2, 1)),
    ]
    out = [check_eigenform_horizon(*c) for c in cases]
    assert out[0]["margin"] == "2" and out[0]["steps_to_r"] == "4"
    assert out[2]["steps_to_r"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
