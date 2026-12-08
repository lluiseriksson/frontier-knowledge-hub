"""Exact-Q verifier for SURA differential-thruster ASV surge-yaw allocation and inverse wrench solve (arXiv:2612.11216)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def asv_check(y1: Fraction, y2: Fraction, du: Fraction, dr: Fraction, f1: Fraction, f2: Fraction):
    det_b = y1 - y2
    assert det_b != 0
    surge_force = f1 + f2
    yaw_torque = -y1 * f1 - y2 * f2
    u_steady = surge_force / du
    r_steady = yaw_torque / dr
    # Exact analytic inverse of [[1, 1], [-y1, -y2]] * [f1, f2] = [surge_force, yaw_torque]
    f1_rec = (-y2 * surge_force - yaw_torque) / det_b
    f2_rec = (y1 * surge_force + yaw_torque) / det_b
    assert f1_rec == f1 and f2_rec == f2
    return {"u_steady": str(u_steady), "r_steady": str(r_steady), "det_b": str(det_b)}


def main() -> None:
    cases = [
        (Fraction(-1, 2), Fraction(1, 2), Fraction(12, 1), Fraction(4, 1), Fraction(30, 1), Fraction(30, 1)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(12, 1), Fraction(4, 1), Fraction(18, 1), Fraction(-18, 1)),
        (Fraction(-2, 5), Fraction(3, 5), Fraction(10, 1), Fraction(5, 1), Fraction(25, 1), Fraction(15, 1)),
    ]
    out = [asv_check(*c) for c in cases]
    assert out[0]["r_steady"] == "0" and out[1]["u_steady"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
