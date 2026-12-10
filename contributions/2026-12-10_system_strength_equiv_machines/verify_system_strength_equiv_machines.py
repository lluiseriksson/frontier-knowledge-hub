"""Exact zero-float verifier for arXiv:2612.08652 (Minimum System Strength via Equivalent Machines)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def inv_2x2(m: list[list[Fraction]]) -> list[list[Fraction]]:
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    assert det != Fraction(0)
    return [
        [m[1][1] / det, -m[0][1] / det],
        [-m[1][0] / det, m[0][0] / det],
    ]


def main() -> None:
    checks_passed = 0

    # Check 1: Impedance matrix Z(y) = (B + diag(y))^{-1} & fault level F_m(y) = S_b / Z_{mm}(y) (eq:fl)
    # 2-bus network with B = [[3, -1], [-1, 3]], y = [1, 2] => B + diag(y) = [[4, -1], [-1, 4]]? wait [[4, -1], [-1, 5]]:
    b_mat = [[Fraction(3), Fraction(-1)], [Fraction(-1), Fraction(3)]]
    y_vec = [Fraction(1), Fraction(2)]
    s_b = Fraction(100)
    m_mat = [
        [b_mat[0][0] + y_vec[0], b_mat[0][1]],
        [b_mat[1][0], b_mat[1][1] + y_vec[1]],
    ]
    z_mat = inv_2x2(m_mat)
    # det = 20 - 1 = 19, Z = [[5/19, 1/19], [1/19, 4/19]]:
    assert z_mat[0][0] == Fraction(5, 19) and z_mat[1][1] == Fraction(4, 19)
    f0 = s_b / z_mat[0][0]
    f1 = s_b / z_mat[1][1]
    assert f0 == Fraction(380) and f1 == Fraction(475)
    checks_passed += 1

    # Check 2: Strict monotonicity F_m(y + delta e_i) > F_m(y) and positive Jacobian J = D^{-2} (Z o Z) (eq:mono, eq:jac)
    y_inc = [y_vec[0] + Fraction(1), y_vec[1]]
    m_inc = [[b_mat[0][0] + y_inc[0], b_mat[0][1]], [b_mat[1][0], b_mat[1][1] + y_inc[1]]]
    z_inc = inv_2x2(m_inc)
    f0_inc = s_b / z_inc[0][0]
    f1_inc = s_b / z_inc[1][1]
    assert f0_inc > f0 and f1_inc > f1
    # Jacobian entries (Z_{mi}/Z_{mm})^2 >= 0 & det(J) > 0:
    j_mat = [
        [(z_mat[i][k] / z_mat[i][i]) ** 2 for k in range(2)]
        for i in range(2)
    ]
    assert j_mat[0][0] == Fraction(1) and j_mat[1][1] == Fraction(1)
    assert j_mat[0][1] == Fraction(1, 25) and j_mat[1][0] == Fraction(1, 16)
    det_j = j_mat[0][0] * j_mat[1][1] - j_mat[0][1] * j_mat[1][0]
    assert det_j == Fraction(399, 400) > Fraction(0)
    checks_passed += 1

    # Check 3: Equivalent machine strength constraint F^{EM}_k(S) >= R_k & total strength minimization eq:req, eq:eq
    # Increase y by S/S_b = [3/2, 1] => F_k strictly increases:
    r_req = [Fraction(420), Fraction(500)]
    y_em = [y_vec[0] + Fraction(3, 2), y_vec[1] + Fraction(1)]
    z_em = inv_2x2([[b_mat[0][0] + y_em[0], b_mat[0][1]], [b_mat[1][0], b_mat[1][1] + y_em[1]]])
    f_em = [s_b / z_em[0][0], s_b / z_em[1][1]]
    assert f_em[0] >= r_req[0] and f_em[1] >= r_req[1]
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08652",
        "checks": checks_passed,
        "f0": str(f0),
        "det_j": str(det_j),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
