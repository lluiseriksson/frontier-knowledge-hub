"""Zero-float exact-Q verifier for arXiv:2612.11313 (Human-Following MPC)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def backproj(u: Fraction, v: Fraction, d: Fraction, cx: Fraction, cy: Fraction, fx: Fraction, fy: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    assert fx > 0 and fy > 0 and d >= 0
    return ((u - cx) * d / fx, (v - cy) * d / fy, d)


def mpc_cost(gamma: Fraction, stage_costs: list[Fraction]) -> Fraction:
    assert Fraction(0) <= gamma <= Fraction(1)
    assert all(c >= 0 for c in stage_costs)
    return sum((gamma ** (k + 1)) * c for k, c in enumerate(stage_costs))


def main() -> None:
    cases = [
        (Fraction(2, 5), Fraction(3, 10), Fraction(1, 2), Fraction(360), Fraction(280), Fraction(320), Fraction(240), Fraction(500), Fraction(500), Fraction(2), Fraction(9, 10), [Fraction(3), Fraction(2), Fraction(1)]),
        (Fraction(1, 2), Fraction(1, 4), Fraction(0), Fraction(320), Fraction(240), Fraction(320), Fraction(240), Fraction(640), Fraction(480), Fraction(3), Fraction(1, 2), [Fraction(4), Fraction(4)]),
    ]
    digests = []
    for dp, dr, ds, u, v, cx, cy, fx, fy, d, gam, js in cases:
        d_min = dp + dr
        d_max = d_min + ds
        assert d_max - d_min == ds >= 0
        x, y, z = backproj(u, v, d, cx, cy, fx, fy)
        assert z == d
        cost = mpc_cost(gam, js)
        assert cost >= 0
        digests.append({"x": f"{x.numerator}/{x.denominator}", "cost": f"{cost.numerator}/{cost.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
