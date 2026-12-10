"""Exact rational matrix verifier for low-rank feature shift transfer risk R_rho, block covariance Schur positivity, and exact two-regime risk shift identity (arXiv:2612.09556)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def tr(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k, c = len(A), len(B), len(B[0])
    return [[sum(A[i][m] * B[m][j] for m in range(k)) for j in range(c)] for i in range(r)]


def mat_T(A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def risk_R_rho(
    alpha: Fraction, beta: Fraction, rho: Fraction,
    D: list[list[Fraction]], Bc: list[list[Fraction]], Bn: list[list[Fraction]], b_vec: list[Fraction]
) -> Fraction:
    """Exact paper equation: R_rho(B, b) = (1/4)*[tr(D^2) - 2*tr(B^T K_rho) + tr(B^T S_rho B) + ||b||^2],
    where S_rho = [[alpha I, rho I], [rho I, beta I]] and K_rho = [D; rho D]."""
    d_sq = tr(mat_mul(mat_T(D), D))
    tr_BT_K = tr(mat_mul(mat_T(Bc), D)) + rho * tr(mat_mul(mat_T(Bn), D))
    tr_BT_SB = (
        alpha * tr(mat_mul(mat_T(Bc), Bc))
        + 2 * rho * tr(mat_mul(mat_T(Bc), Bn))
        + beta * tr(mat_mul(mat_T(Bn), Bn))
    )
    b_sq = sum(x * x for x in b_vec)
    return Fraction(1, 4) * (d_sq - 2 * tr_BT_K + tr_BT_SB + b_sq)


def main() -> None:
    checks = 0

    # Check 1: Exact risk shift identity R_rho - R_{rho_0} == ((rho - rho_0)/2) * [tr(B_c^T B_n) - tr(B_n^T D)] identically!
    alpha, beta = Fraction(3, 2), Fraction(4, 3)
    D = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(2)]]
    Bc = [[Fraction(3, 4), Fraction(1, 4)], [Fraction(-1, 2), Fraction(1)]]
    Bn = [[Fraction(1, 2), Fraction(-1, 3)], [Fraction(2, 3), Fraction(1, 2)]]
    b_vec = [Fraction(1, 5), Fraction(-2, 5)]
    rho0 = Fraction(1, 4)
    r0 = risk_R_rho(alpha, beta, rho0, D, Bc, Bn, b_vec)
    tr_Bcn = tr(mat_mul(mat_T(Bc), Bn))
    tr_BnD = tr(mat_mul(mat_T(Bn), D))
    for rho in [Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(4, 5)]:
        assert alpha * beta - rho * rho > 0  # Schur positivity!
        rr = risk_R_rho(alpha, beta, rho, D, Bc, Bn, b_vec)
        rhs = Fraction(rho - rho0, 2) * (tr_Bcn - tr_BnD)
        assert rr - r0 == rhs
    checks += 1

    # Check 2: Closed-form stationary optimum of R_rho(Bc, Bn, b=0):
    # First-order conditions: alpha*Bc + rho*Bn = D and rho*Bc + beta*Bn = rho*D
    # Exact solution: denom = alpha*beta - rho^2 > 0 => Bc* = rho^2? Check: alpha*Bc + rho*Bn = D, rho*Bc + beta*Bn = rho*D!
    # Solve 2x2: Bc* = (beta - rho^2)/(alpha*beta - rho^2) * D, Bn* = rho*(alpha - 1)/(alpha*beta - rho^2) * D!
    rho = Fraction(1, 2)
    denom = alpha * beta - rho * rho  # (3/2)*(4/3) - 1/4 = 2 - 1/4 = 7/4
    assert denom == Fraction(7, 4)
    c_scale = (beta - rho * rho) / denom
    n_scale = rho * (alpha - 1) / denom
    Bc_opt = [[c_scale * D[i][j] for j in range(2)] for i in range(2)]
    Bn_opt = [[n_scale * D[i][j] for j in range(2)] for i in range(2)]
    r_opt = risk_R_rho(alpha, beta, rho, D, Bc_opt, Bn_opt, [Fraction(0), Fraction(0)])
    # Compare against non-optimal perturbed weights: R_opt strictly smaller than R(Bc, Bn, b)!
    r_sub = risk_R_rho(alpha, beta, rho, D, Bc, Bn, b_vec)
    assert r_opt < r_sub and r_opt >= 0
    checks += 1

    # Check 3: Ridge-regularized alignment matrix C_hat = (H_c^T H_c / m + 1e-3 I)^{-1} H_c^T Y_c / m (exact rational 2x2)
    # Use H_c = [[1, 0], [0, 2], [1, 1]], m=3, lam = 1/1000
    Hc = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(2)], [Fraction(1), Fraction(1)]]
    Yc = [[Fraction(2)], [Fraction(3)], [Fraction(3)]]
    m_cnt = Fraction(3)
    lam = Fraction(1, 1000)
    HtH = mat_mul(mat_T(Hc), Hc)
    G = [[HtH[i][j] / m_cnt + (lam if i == j else Fraction(0)) for j in range(2)] for i in range(2)]
    det_G = G[0][0] * G[1][1] - G[0][1] * G[1][0]
    assert det_G > 0
    inv_G = [
        [G[1][1] / det_G, -G[0][1] / det_G],
        [-G[1][0] / det_G, G[0][0] / det_G],
    ]
    HtY = mat_mul(mat_T(Hc), Yc)
    rhs_m = [[HtY[0][0] / m_cnt], [HtY[1][0] / m_cnt]]
    C_hat = mat_mul(inv_G, rhs_m)
    # Verify exact normal equation G * C_hat == H_c^T Y_c / m!
    assert mat_mul(G, C_hat) == rhs_m
    checks += 1

    payload = {
        "paper": "arXiv:2612.09556",
        "checks": checks,
        "r_opt": str(r_opt),
        "c_hat": [str(C_hat[0][0]), str(C_hat[1][0])],
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
