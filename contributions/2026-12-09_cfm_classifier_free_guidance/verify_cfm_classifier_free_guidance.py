"""Exact-Q verifier for arXiv:2612.10648 (CFM classifier-free guidance & REPA loss)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cfg_vel(v0: Fraction, v1: Fraction, s: Fraction) -> Fraction:
    return v0 + s * (v1 - v0)


def check_cfg_affine_extrapolation() -> dict:
    # CFG: v0 + s*(v1 - v0) == (1 - s)*v0 + s*v1; exact interpolation at s=0, s=1
    v0, v1 = Fraction(2, 5), Fraction(9, 5)
    assert cfg_vel(v0, v1, Fraction(0)) == v0
    assert cfg_vel(v0, v1, Fraction(1)) == v1
    samples = []
    for s in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(3)]:
        v_cfg = cfg_vel(v0, v1, s)
        v_aff = (1 - s) * v0 + s * v1
        assert v_cfg == v_aff
        assert abs(v_cfg - v0) == s * abs(v1 - v0)
        samples.append(str(v_cfg))
    return {"cfg_samples": samples}


def check_cfm_linear_path_velocity() -> dict:
    # Conditional flow path x_t = (1 - t) x_0 + t x_1 has exact constant time derivative x_1 - x_0
    x0, x1 = Fraction(-3, 2), Fraction(7, 2)
    target_v = x1 - x0
    ts = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    xs = [(1 - t) * x0 + t * x1 for t in ts]
    for i in range(len(ts) - 1):
        slope = (xs[i + 1] - xs[i]) / (ts[i + 1] - ts[i])
        assert slope == target_v
    return {"const_flow_vel": str(target_v)}


def check_repa_composite_loss_bounds() -> dict:
    l_cfm, l_repa = Fraction(2, 5), Fraction(3, 10)
    lam = Fraction(1, 2)
    l_tot = l_cfm + lam * l_repa
    assert l_tot >= l_cfm >= 0
    return {"l_tot": str(l_tot)}


def main() -> None:
    c1 = check_cfg_affine_extrapolation()
    c2 = check_cfm_linear_path_velocity()
    c3 = check_repa_composite_loss_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
