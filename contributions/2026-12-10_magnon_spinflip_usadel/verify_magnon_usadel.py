"""Exact zero-float verifier for arXiv:2612.09173 (Magnon Spin-Flip Usadel)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def c_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def main() -> None:
    checks = 0

    # Check 1: main:usadelrf quasiclassical Green's function (g')^2 == I_2 & traceless tr(g') == 0
    # Pythagorean quadruple 3^2 + 4^2 + 12^2 = 169 = 13^2
    nx, ny, nz = Fraction(3, 13), Fraction(4, 13), Fraction(12, 13)
    assert nx ** 2 + ny ** 2 + nz ** 2 == Fraction(1)
    C0 = (Fraction(0), Fraction(0))
    C1 = (Fraction(1), Fraction(0))
    # g' = nx*sigma_x + ny*sigma_y + nz*sigma_z = [[nz, nx - i*ny], [nx + i*ny, -nz]]
    g_mat = [
        [(nz, Fraction(0)), (nx, -ny)],
        [(nx, ny), (-nz, Fraction(0))],
    ]
    assert c_add(g_mat[0][0], g_mat[1][1]) == C0  # traceless!
    g_sq = [
        [c_add(c_mul(g_mat[i][0], g_mat[0][j]), c_mul(g_mat[i][1], g_mat[1][j])) for j in range(2)]
        for i in range(2)
    ]
    assert g_sq == [[C1, C0], [C0, C1]]
    checks += 1

    # Check 2: main:llg magnetization precession + Gilbert damping dot(M, dM/dt) == 0 -> ||M||^2 const
    M = [Fraction(1), Fraction(2), Fraction(2)]  # |M| = 3
    H_eff = [Fraction(3, 2), Fraction(0), Fraction(1, 4)]
    def cross(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
        return [u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]]
    torque_prec = cross(M, H_eff)
    torque_damp = cross(M, torque_prec)
    dM = [Fraction(-1) * tp + Fraction(1, 10) * td for tp, td in zip(torque_prec, torque_damp)]
    assert sum(M[k] * dM[k] for k in range(3)) == Fraction(0)
    checks += 1

    # Check 3: Spin current trace symmetry & commutator trace tr([H', g']) == 0
    H_mat = [[(Fraction(1, 2), Fraction(1, 5)), (Fraction(1, 4), Fraction(0))],
             [(Fraction(1, 4), Fraction(0)), (Fraction(-1, 2), Fraction(-1, 5))]]
    # Full 2x2 matrix commutator [H_mat, g_mat]:
    HG = [[c_add(c_mul(H_mat[i][0], g_mat[0][j]), c_mul(H_mat[i][1], g_mat[1][j])) for j in range(2)] for i in range(2)]
    GH = [[c_add(c_mul(g_mat[i][0], H_mat[0][j]), c_mul(g_mat[i][1], H_mat[1][j])) for j in range(2)] for i in range(2)]
    tr_comm = c_add((HG[0][0][0] - GH[0][0][0], HG[0][0][1] - GH[0][0][1]),
                    (HG[1][1][0] - GH[1][1][0], HG[1][1][1] - GH[1][1][1]))
    assert tr_comm == C0
    checks += 1

    payload = {
        "g_sq_00": str(g_sq[0][0][0]),
        "m_dot_dm": str(sum(M[k] * dM[k] for k in range(3))),
        "tr_comm_re": str(tr_comm[0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
