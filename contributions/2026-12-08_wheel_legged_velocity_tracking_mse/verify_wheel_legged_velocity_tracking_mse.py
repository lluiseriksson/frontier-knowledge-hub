"""Exact-Q verifier for wheel-legged command tracking error E_v = (1/T) sum ||v_t - v^cmd||_2^2 and bias-variance split (arXiv:2612.11178)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def c3_vel_check(traj_v: list[tuple[Fraction, Fraction]], v_cmd: tuple[Fraction, Fraction]):
    t_steps = len(traj_v)
    assert t_steps > 0
    step_errs = [(vx - v_cmd[0]) ** 2 + (vy - v_cmd[1]) ** 2 for vx, vy in traj_v]
    e_v = sum(step_errs) / t_steps
    mean_v = (sum(vx for vx, _ in traj_v) / t_steps, sum(vy for _, vy in traj_v) / t_steps)
    bias2 = (mean_v[0] - v_cmd[0]) ** 2 + (mean_v[1] - v_cmd[1]) ** 2
    var_v = sum((vx - mean_v[0]) ** 2 + (vy - mean_v[1]) ** 2 for vx, vy in traj_v) / t_steps
    assert e_v == bias2 + var_v
    assert e_v >= 0 and bias2 >= 0 and var_v >= 0
    return {"e_v": str(e_v), "bias2": str(bias2), "var_v": str(var_v)}


def main() -> None:
    cases = [
        ([(Fraction(1), Fraction(0)), (Fraction(2), Fraction(1)), (Fraction(3), Fraction(0))], (Fraction(2), Fraction(1, 2))),
        ([(Fraction(3, 2), Fraction(-1, 2)), (Fraction(3, 2), Fraction(-1, 2))], (Fraction(3, 2), Fraction(-1, 2))),
        ([(Fraction(0), Fraction(0)), (Fraction(4), Fraction(2))], (Fraction(1), Fraction(1))),
    ]
    out = [c3_vel_check(*c) for c in cases]
    assert out[1]["e_v"] == "0" and out[2]["bias2"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
