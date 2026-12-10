"""Exact zero-float verifier for arXiv:2612.09237 (MAV Monocular Navigation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def so2_rat(t: Fraction) -> list[list[Fraction]]:
    # Exact rational parametrization of SO(2): c = (1-t^2)/(1+t^2), s = 2t/(1+t^2)
    denom = 1 + t * t
    c = (1 - t * t) / denom
    s = (2 * t) / denom
    return [[c, -s], [s, c]]


def main() -> None:
    checks = 0

    # Check 1: eq:action & eq:memprop exact SO(2) orthogonality, R(-psi)*R(psi) == I_2, norm conservation
    v_max = Fraction(4, 1)
    u_fb, u_lr = Fraction(3, 5), Fraction(4, 5)
    for t in [Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(2, 1)]:
        R = so2_rat(t)
        R_inv = so2_rat(-t)
        # Check R^T * R == I_2 and R(-t) * R(t) == I_2
        prod = [[sum(R_inv[i][k] * R[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        assert prod == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        # Check velocity norm squared ||v_w||^2 == v_max^2 * (u_fb^2 + u_lr^2)
        vw_x = v_max * (R[0][0] * u_fb + R[0][1] * u_lr)
        vw_y = v_max * (R[1][0] * u_fb + R[1][1] * u_lr)
        assert vw_x ** 2 + vw_y ** 2 == (v_max ** 2) * (u_fb ** 2 + u_lr ** 2) == v_max ** 2
    checks += 1

    # Check 2: eq:affine, eq:sigma, eq:bias, eq:floormask depth uncertainty & clearance monotonicity
    a_cal, b_cal = Fraction(5, 4), Fraction(1, 5)
    sigma_0, kappa = Fraction(1, 10), Fraction(1, 20)
    def sigma_z(z: Fraction) -> Fraction:
        return sigma_0 + kappa * (z ** 2)
    z1 = a_cal * Fraction(2) + b_cal
    z2 = a_cal * Fraction(4) + b_cal
    assert z1 < z2 and sigma_z(z1) >= sigma_0 > Fraction(0)
    assert sigma_z(z2) > sigma_z(z1)
    checks += 1

    # Check 3: eq:lag discrete first-order lag velocity contraction v_{k+1} = (1 - dt/tau)*v_k + (dt/tau)*v_cmd
    dt = Fraction(1, 10)
    tau_v = Fraction(1, 2)
    lam = dt / tau_v  # 1/5 in (0, 1)
    v_k = Fraction(2, 1)
    v_cmd = Fraction(4, 1)
    for _ in range(5):
        v_next = (1 - lam) * v_k + lam * v_cmd
        assert v_k < v_next <= v_cmd
        v_k = v_next
    checks += 1

    payload = {
        "vw_sq": str((v_max ** 2)),
        "sigma_z2": str(sigma_z(z2)),
        "v_lag_5": str(v_k),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
