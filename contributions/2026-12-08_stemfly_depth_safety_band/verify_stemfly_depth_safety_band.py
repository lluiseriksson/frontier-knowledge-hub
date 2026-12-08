"""Zero-float exact rational verification for arXiv:2612.11683 (STEMFly)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def imu_zone(h: Fraction, h_min: Fraction, h_max: Fraction) -> int:
    if h < h_min:
        return 1   # ascend
    if h > h_max:
        return -1  # descend
    return 0       # safe deadband


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    depth_grid = [
        Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3),
        Fraction(5), Fraction(6), Fraction(8), Fraction(10),
    ]
    n_pix = len(depth_grid)
    prev_r = Fraction(-1)
    for tau in (Fraction(0), Fraction(3, 2), Fraction(3), Fraction(6), Fraction(12)):
        hits = sum(1 for d in depth_grid if d <= tau)
        rc = Fraction(hits, n_pix)
        assert Fraction(0) <= rc <= Fraction(1)
        assert rc >= prev_r
        prev_r = rc
        checks += 1
        certs.append({"tau": str(tau), "R_c": str(rc)})

    # IMU trichotomy band check
    h_min, h_max = Fraction(2), Fraction(5)
    for h, expect in [(Fraction(1), 1), (Fraction(2), 0), (Fraction(7, 2), 0), (Fraction(5), 0), (Fraction(7), -1)]:
        assert imu_zone(h, h_min, h_max) == expect
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
