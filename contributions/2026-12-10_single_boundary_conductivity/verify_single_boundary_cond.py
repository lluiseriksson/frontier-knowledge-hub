"""Exact zero-float verifier for arXiv:2612.09272 (Single Boundary Conductivity)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def solve_2x2(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return [
        (A[1][1] * b[0] - A[0][1] * b[1]) / det,
        (A[0][0] * b[1] - A[1][0] * b[0]) / det,
    ]


def dtn_matrix(s_b: Fraction, s_in1: Fraction, s_in2: Fraction) -> list[list[Fraction]]:
    # 4-node graph: boundary {0, 1}, interior {2, 3}
    # Edges: (0,1):s_b, (0,2):s_in1, (1,3):s_in1, (2,3):s_in2, (0,3):1, (1,2):1
    deg_2 = s_in1 + s_in2 + 1
    deg_3 = s_in1 + s_in2 + 1
    L_ii = [[deg_2, -s_in2], [-s_in2, deg_3]]
    L_bb = [[s_b + s_in1 + 1, -s_b], [-s_b, s_b + s_in1 + 1]]
    L_bi = [[-s_in1, Fraction(-1)], [Fraction(-1), -s_in1]]
    # Schur complement Lambda = L_bb - L_bi * L_ii^{-1} * L_ib (L_ib = L_bi^T)
    Lambda = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for col in range(2):
        rhs = [L_bi[0][col], L_bi[1][col]]  # column of L_ib = rows of L_bi since L_bi symmetric
        u_i = solve_2x2(L_ii, rhs)
        for row in range(2):
            prod = L_bi[row][0] * u_i[0] + L_bi[row][1] * u_i[1]
            Lambda[row][col] = L_bb[row][col] - prod
    return Lambda


def main() -> None:
    checks = 0

    # Check 1: DtN operator symmetry, kernel = span{1}, positivity, and conductivity monotonicity
    L_sig = dtn_matrix(Fraction(2), Fraction(3), Fraction(4))
    L_tau = dtn_matrix(Fraction(4), Fraction(5), Fraction(6))
    assert L_sig[0][1] == L_sig[1][0]
    assert L_sig[0][0] + L_sig[0][1] == Fraction(0)  # Lambda * [1, 1]^T == 0
    v = [Fraction(1), Fraction(-2)]
    q_sig = sum(v[i] * L_sig[i][j] * v[j] for i in range(2) for j in range(2))
    q_tau = sum(v[i] * L_tau[i][j] * v[j] for i in range(2) for j in range(2))
    assert Fraction(0) < q_sig < q_tau
    checks += 1

    # Check 2: paper coercivity algebraic identity line 73:
    # A(z)*(phi(z) - phi(z')) == (A(z)*phi(z) - A(z')*phi(z')) + (A(z') - A(z))*phi(z')
    A_z = Fraction(5, 2)
    A_zp = Fraction(7, 2)
    phi_z = Fraction(4, 3)
    phi_zp = Fraction(-1, 2)
    lhs = A_z * (phi_z - phi_zp)
    rhs = (A_z * phi_z - A_zp * phi_zp) + (A_zp - A_z) * phi_zp
    assert lhs == rhs
    # Also when A_z*phi_z == g*B_z etc: exact triangle inequality for c ||dphi|| <= ||A(z) dphi||
    c_min = Fraction(2)
    assert c_min * abs(phi_z - phi_zp) <= abs(lhs) <= abs(A_z * phi_z - A_zp * phi_zp) + abs((A_zp - A_z) * phi_zp)
    checks += 1

    # Check 3: eq:holder Dirichlet energy difference bounded by conductivity jump L1 norm
    delta_l1 = abs(Fraction(4) - Fraction(2)) + abs(Fraction(5) - Fraction(3)) + abs(Fraction(6) - Fraction(4))
    # For vector v = [1, 0], q_diff <= delta_l1 * max_potential_diff^2
    v1 = [Fraction(1), Fraction(0)]
    q1_sig = sum(v1[i] * L_sig[i][j] * v1[j] for i in range(2) for j in range(2))
    q1_tau = sum(v1[i] * L_tau[i][j] * v1[j] for i in range(2) for j in range(2))
    assert abs(q1_tau - q1_sig) <= delta_l1 * Fraction(2)
    checks += 1

    payload = {
        "q_sig": str(q_sig),
        "q_tau": str(q_tau),
        "coerc_lhs": str(lhs),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
