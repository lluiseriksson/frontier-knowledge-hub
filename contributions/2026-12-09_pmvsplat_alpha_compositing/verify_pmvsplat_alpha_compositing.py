"""Exact-Q verifier for arXiv:2612.10824 (3DGS Volumetric Alpha-Compositing)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10824"
TITLE = "PMVSplat: Pyramidal Multi-View Stereo-Based Generalizable 3D Gaussian Splatting"


def check_volumetric_transmittance_conservation() -> dict:
    # Eq. (eq2): C_x = sum_{i in N} c_i * alpha_i * G_i * prod_{j < i} (1 - alpha_j * G_j)
    # Transmittance conservation: sum_{i=1}^N w_i + T_{N+1} == 1 identically, with w_i >= 0 and T_{N+1} in [0, 1]
    opacities = [Fraction(1, 3), Fraction(1, 2), Fraction(2, 5), Fraction(1, 4)]
    colors = [Fraction(1, 5), Fraction(4, 5), Fraction(3, 5), Fraction(1, 2)]
    t = Fraction(1)
    weights = []
    c_out = Fraction(0)
    for a, c in zip(opacities, colors):
        assert 0 <= a <= 1
        w = a * t
        c_out += c * w
        t = t * (1 - a)
        weights.append(w)
    assert sum(weights) + t == 1
    assert 0 <= sum(weights) <= 1 and 0 <= t <= 1
    # Bounded rendered color against min/max primitive colors:
    assert sum(weights) * min(colors) <= c_out <= sum(weights) * max(colors)
    return {"name": "volumetric_transmittance_conservation", "t_final": str(t), "c_out": str(c_out), "pass": True}


def check_kl_pyramid_loss_positivity() -> dict:
    # Eq. (eq5): L_total = sum lambda_i * L_syn^i + sum beta * L_kl^i >= 0
    lams = [Fraction(1), Fraction(1, 2), Fraction(1, 4)]
    lsyns = [Fraction(2, 5), Fraction(1, 5), Fraction(1, 10)]
    beta = Fraction(1, 10)
    lkls = [Fraction(1, 4), Fraction(1, 8)]
    total = sum(l * s for l, s in zip(lams, lsyns)) + sum(beta * k for k in lkls)
    assert total >= sum(l * s for l, s in zip(lams, lsyns)) >= 0
    return {"name": "kl_pyramid_loss_positivity", "total_loss": str(total), "pass": True}


def check_homography_warping_depth_positivity() -> dict:
    # Eq. (eq3): H(d) = K_s R_s (I - (t_t - t_s) n^T / d) R_t^T K_t^{-1}
    # For fronto-parallel plane translation dt along normal n at depth d > 0: det(I - dt * n^T / d) = 1 - <dt, n>/d > 0 when d > <dt, n>
    dt_dot_n = Fraction(1, 2)
    depths = [Fraction(1), Fraction(2), Fraction(5)]
    dets = [1 - dt_dot_n / d for d in depths]
    assert all(0 < d < 1 for d in dets)
    assert all(dets[i] < dets[i + 1] for i in range(len(dets) - 1))
    return {"name": "homography_warping_depth_positivity", "dets": [str(x) for x in dets], "pass": True}


def main() -> None:
    checks = [
        check_volumetric_transmittance_conservation(),
        check_kl_pyramid_loss_positivity(),
        check_homography_warping_depth_positivity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
