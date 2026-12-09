"""Exact-Q verifier for arXiv:2612.10522 (Type-XY Spin-Orbit Torque Switching Energy)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_unit_magnetization_sphere() -> dict:
    # Exact Pythagorean unit magnetization vectors m = (mx, my, mz) on S^2 with mx^2 + my^2 + mz^2 == 1
    # (2/7, 3/7, 6/7) and (2/3, 2/3, 1/3) and (1/3, 2/3, -2/3)
    vecs = [
        (Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)),
        (Fraction(2, 3), Fraction(2, 3), Fraction(1, 3)),
        (Fraction(1, 3), Fraction(2, 3), Fraction(-2, 3)),
    ]
    for mx, my, mz in vecs:
        assert mx * mx + my * my + mz * mz == 1
        assert Fraction(0) <= 1 - mz * mz == mx * mx + my * my
    return {"checked_vectors": len(vecs)}


def check_anisotropy_energy_and_xy_barrier() -> dict:
    # From eqn:Energy & w_bxy: w = (1/2) * B_0 * (Nx mx^2 + Ny my^2 + Nz mz^2) + K_u*(1 - mz^2)
    # In-plane difference between m_x=(1,0,0) and m_y=(0,1,0) equals (1/2) * B_0 * (Nx - Ny) == w_bxy!
    B0 = Fraction(2)
    Nx, Ny, Nz = Fraction(1, 2), Fraction(1, 5), Fraction(3, 10)
    assert Nx + Ny + Nz == 1
    Ku = Fraction(3, 4)

    def energy(mx, my, mz) -> Fraction:
        return Fraction(1, 2) * B0 * (Nx * mx * mx + Ny * my * my + Nz * mz * mz) + Ku * (1 - mz * mz)

    w_x = energy(Fraction(1), Fraction(0), Fraction(0))
    w_y = energy(Fraction(0), Fraction(1), Fraction(0))
    w_bxy = Fraction(1, 2) * B0 * (Nx - Ny)
    assert w_x - w_y == w_bxy == Fraction(3, 10)
    return {"w_x": str(w_x), "w_y": str(w_y), "w_bxy": str(w_bxy)}


def check_damping_factor_positivity() -> dict:
    # From SOT equations: prefactor gamma_0 / ((1 + alpha^2) * mu0 * Ms) > 0 strictly bounded by gamma_0/(mu0*Ms)
    alpha = Fraction(1, 10)
    scale = Fraction(1, 1 + alpha * alpha)
    assert Fraction(0) < scale == Fraction(100, 101) < 1
    return {"damping_scale": str(scale)}


def main() -> None:
    c1 = check_unit_magnetization_sphere()
    c2 = check_anisotropy_energy_and_xy_barrier()
    c3 = check_damping_factor_positivity()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
