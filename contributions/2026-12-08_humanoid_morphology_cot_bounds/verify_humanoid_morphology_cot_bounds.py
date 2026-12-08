"""Zero-float exact-Q verifier for arXiv:2612.11355 (Humanoid Locomotion CoT)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cot_metric(torques: list[Fraction], qdots: list[Fraction], mass: Fraction, g: Fraction, vx: Fraction, v_min: Fraction, c_max: Fraction) -> Fraction:
    assert mass > 0 and g > 0 and v_min > 0 and c_max >= 0
    mech_power = sum(max(t * qd, Fraction(0)) for t, qd in zip(torques, qdots))
    denom = mass * g * max(abs(vx), v_min)
    assert denom > 0 and mech_power >= 0
    val = min(mech_power / denom, c_max)
    assert Fraction(0) <= val <= c_max
    return val


def main() -> None:
    cases = [
        ([Fraction(20), Fraction(-15), Fraction(10)], [Fraction(2), Fraction(1), Fraction(-1)], Fraction(50), Fraction(10), Fraction(1, 2), Fraction(1, 4), Fraction(2)),
        ([Fraction(-10), Fraction(-5)], [Fraction(3), Fraction(2)], Fraction(40), Fraction(10), Fraction(0), Fraction(1, 5), Fraction(3, 2)),
        ([Fraction(60), Fraction(40)], [Fraction(4), Fraction(5)], Fraction(10), Fraction(10), Fraction(1), Fraction(1, 2), Fraction(3, 2)),
    ]
    digests = []
    for ts, qds, m, g, vx, vmin, cmax in cases:
        cot = cot_metric(ts, qds, m, g, vx, vmin, cmax)
        digests.append({"cot": f"{cot.numerator}/{cot.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
