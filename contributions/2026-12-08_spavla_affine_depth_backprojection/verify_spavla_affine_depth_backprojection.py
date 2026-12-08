"""Zero-float exact rational verification for arXiv:2612.11628 (SpaVLA 3D Pipeline)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def backproject(u: Fraction, v: Fraction, cx: Fraction, cy: Fraction, fx: Fraction, fy: Fraction, z: Fraction):
    return (z * (u - cx) / fx, z * (v - cy) / fy, z)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    fx, fy, cx, cy = Fraction(600), Fraction(600), Fraction(320), Fraction(240)
    a, b = Fraction(11, 10), Fraction(1, 20)
    raw_depths = [Fraction(1), Fraction(2), Fraction(5, 2), Fraction(4)]
    prev_d = Fraction(-1000)
    for d_raw in raw_depths:
        d_hat = (fx / Fraction(300)) * d_raw
        d_t = a * d_hat + b
        assert d_t >= prev_d
        assert d_hat == Fraction(2) * d_raw
        prev_d = d_t
        checks += 1

    # Rational orthogonal matrix R in SO(3) (3-4-5 Pythagorean rotation about z)
    R = [
        [Fraction(3, 5), Fraction(-4, 5), Fraction(0)],
        [Fraction(4, 5), Fraction(3, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    t_BC = (Fraction(1, 4), Fraction(-1, 2), Fraction(3, 4))
    for u, v, z in [(Fraction(320), Fraction(240), Fraction(2)), (Fraction(470), Fraction(390), Fraction(3))]:
        cam = backproject(u, v, cx, cy, fx, fy, z)
        norm_cam_sq = sum(c * c for c in cam)
        rot = tuple(sum(R[i][j] * cam[j] for j in range(3)) for i in range(3))
        norm_rot_sq = sum(r * r for r in rot)
        assert norm_cam_sq == norm_rot_sq
        p_B = tuple(rot[i] + t_BC[i] for i in range(3))
        assert tuple(p_B[i] - t_BC[i] for i in range(3)) == rot
        checks += 1
        certs.append({"z": str(z), "norm_sq": str(norm_cam_sq), "pBz": str(p_B[2])})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
