"""Zero-float exact rational verification for arXiv:2612.11686 (WorldBind)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # Orthogonal 3-4-5 rotation R in SO(3) and pinhole intrinsics K
    R = [
        [Fraction(3, 5), Fraction(-4, 5), Fraction(0)],
        [Fraction(4, 5), Fraction(3, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    RT = [[R[j][i] for j in range(3)] for i in range(3)]
    t = (Fraction(1), Fraction(-2), Fraction(3))
    fx, fy, cx, cy = Fraction(500), Fraction(500), Fraction(250), Fraction(250)

    pts = [
        (Fraction(2), Fraction(1), Fraction(4)),
        (Fraction(-1), Fraction(3), Fraction(5)),
        (Fraction(0), Fraction(0), Fraction(2)),
    ]
    for p in pts:
        rp = [sum(R[i][j] * p[j] for j in range(3)) + t[i] for i in range(3)]
        D = rp[2]
        assert D > 0
        u = fx * (rp[0] / D) + cx
        v = fy * (rp[1] / D) + cy
        # Unproject: D * K^{-1} [u, v, 1]^T - t -> apply R^T
        cam = [D * (u - cx) / fx, D * (v - cy) / fy, D]
        diff = [cam[i] - t[i] for i in range(3)]
        p_rec = tuple(sum(RT[i][j] * diff[j] for j in range(3)) for i in range(3))
        assert p_rec == p
        checks += 1
        certs.append({"D": str(D), "u": str(u), "p0": str(p_rec[0])})

    # CFG multi-branch weights in 3_method: 1/c_S + (c_R - 1)/c_S + (c_S - c_R)/c_S == 1
    for c_s, c_r in [(Fraction(7), Fraction(3)), (Fraction(5), Fraction(2))]:
        w1 = Fraction(1) / c_s
        w2 = (c_r - Fraction(1)) / c_s
        w3 = (c_s - c_r) / c_s
        assert w1 + w2 + w3 == Fraction(1)
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
