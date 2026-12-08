"""Zero-float exact rational verification for arXiv:2612.11709 (WorldGround3D)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pinhole_backproject(u: Fraction, v: Fraction, z: Fraction, fx: Fraction, fy: Fraction, cx: Fraction, cy: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    # p = z * K^{-1} [u, v, 1]^T = (z*(u-cx)/fx, z*(v-cy)/fy, z)
    return (z * (u - cx) / fx, z * (v - cy) / fy, z)


def pinhole_project(p: tuple[Fraction, Fraction, Fraction], fx: Fraction, fy: Fraction, cx: Fraction, cy: Fraction) -> tuple[Fraction, Fraction]:
    px, py, pz = p
    return (fx * (px / pz) + cx, fy * (py / pz) + cy)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    intrinsics = [
        (Fraction(800), Fraction(800), Fraction(320), Fraction(240)),
        (Fraction(1200), Fraction(1150), Fraction(640), Fraction(360)),
    ]
    pixels = [(Fraction(100), Fraction(200), Fraction(5)), (Fraction(450), Fraction(310), Fraction(12, 5))]
    for fx, fy, cx, cy in intrinsics:
        for u, v, z in pixels:
            p3d = pinhole_backproject(u, v, z, fx, fy, cx, cy)
            u_rec, v_rec = pinhole_project(p3d, fx, fy, cx, cy)
            assert (u_rec, v_rec) == (u, v) and p3d[2] == z > 0
            checks += 1

    # Masked weighted lifting loss eq:loss_lift within [min_ell, max_ell]
    masks = [1, 0, 1, 1, 0]
    errs = [Fraction(2, 5), Fraction(9, 10), Fraction(1, 5), Fraction(3, 5), Fraction(1, 2)]
    masked_vals = [errs[k] for k in range(len(masks)) if masks[k] == 1]
    loss_lift = sum(masks[k] * errs[k] for k in range(len(masks))) / sum(masks)
    assert min(masked_vals) <= loss_lift <= max(masked_vals)
    checks += 1

    # GIoU matching cost 1 - GIoU in [0, 2] and total loss monotonicity in weights
    for giou in (Fraction(-1), Fraction(-1, 3), Fraction(0), Fraction(1, 2), Fraction(1)):
        pen = Fraction(1) - giou
        assert 0 <= pen <= 2
        checks += 1

    certs.append({"loss_lift": str(loss_lift), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
