"""Exact zero-float verifier for arXiv:2612.08853 (Semismooth Newton Minimax)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: HS face projector P = I - R_K^T (R_K R_K^T)^{-1} R_K idempotence & kernel (eq:hs-jacobian)
    # R_K = [[1, 1, 0]] (1x3) => R_K R_K^T = 2 => P = I - (1/2)[[1,1,0],[1,1,0],[0,0,0]]
    p_hs = [
        [Fraction(1, 2), Fraction(-1, 2), Fraction(0)],
        [Fraction(-1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    p_sq = [[sum(p_hs[i][k] * p_hs[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert p_sq == p_hs  # P^2 == P
    r_k = [Fraction(1), Fraction(1), Fraction(0)]
    rk_p = [sum(r_k[i] * p_hs[i][j] for i in range(3)) for j in range(3)]
    assert rk_p == [Fraction(0), Fraction(0), Fraction(0)]  # R_K * P == 0
    checks_passed += 1

    # Check 2: Generalized Newton Jacobian J(z; P) = [[H, L], [-P L^T, I - P]] & linear solve (eq:general-newton-matrix)
    # 2D primal SPD H = [[3, 1], [1, 2]], 1D linear face L = [[1], [0]], P_face = [[0]] (active dual face):
    # Wait: test active P = [[1]] (free dual variable) => J = [[3, 1, 1], [1, 2, 0], [-1, 0, 0]]:
    # det(J) = 1 * (0 - (-2)) = 2 != 0!
    j_mat = [
        [Fraction(3), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(2), Fraction(0)],
        [Fraction(-1), Fraction(0), Fraction(0)],
    ]
    det_j = (
        j_mat[0][0] * (j_mat[1][1] * j_mat[2][2] - j_mat[1][2] * j_mat[2][1])
        - j_mat[0][1] * (j_mat[1][0] * j_mat[2][2] - j_mat[1][2] * j_mat[2][0])
        + j_mat[0][2] * (j_mat[1][0] * j_mat[2][1] - j_mat[1][1] * j_mat[2][0])
    )
    assert det_j == Fraction(2)
    # Solve J * dz = [-1, -2, 1]: dz[0] = -1, then 2*dz[1] = -2 - dz[0] = -1 => dz[1] = -1/2, dz[2] = -1 - 3*(-1) - (-1/2) = 5/2
    dz = [Fraction(-1), Fraction(-1, 2), Fraction(5, 2)]
    rhs_chk = [sum(j_mat[r][c] * dz[c] for c in range(3)) for r in range(3)]
    assert rhs_chk == [Fraction(-1), Fraction(-2), Fraction(1)]
    checks_passed += 1

    # Check 3: Moving selector projection identity proj_C(u_hat) - proj_C(u) == P_hat*(u_hat - u) on box [0,1]^2 (eq:all-active-moving-selector)
    def proj_box(u: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (max(Fraction(0), min(Fraction(1), u[0])), max(Fraction(0), min(Fraction(1), u[1])))

    u0 = (Fraction(3, 2), Fraction(1, 3))  # coord 0 active upper (=1), coord 1 free interior (=1/3)
    u1 = (Fraction(7, 4), Fraction(1, 2))  # nearby point in same active face!
    diff_proj = (proj_box(u1)[0] - proj_box(u0)[0], proj_box(u1)[1] - proj_box(u0)[1])
    # Face projector diag(0, 1) applied to (u1 - u0):
    p_face = (Fraction(0) * (u1[0] - u0[0]), Fraction(1) * (u1[1] - u0[1]))
    assert diff_proj == p_face
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08853",
        "checks": checks_passed,
        "det_j": str(det_j),
        "diff_proj": [str(x) for x in diff_proj],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
