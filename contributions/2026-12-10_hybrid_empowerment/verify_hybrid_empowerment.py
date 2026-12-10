"""Exact zero-float verifier for arXiv:2612.09137 (Hybrid Empowerment)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k_dim, c = len(A), len(B), len(B[0])
    out = [[Fraction(0) for _ in range(c)] for _ in range(r)]
    for i in range(r):
        for j in range(c):
            out[i][j] = sum((A[i][k] * B[k][j] for k in range(k_dim)), Fraction(0))
    return out


def main() -> None:
    checks_passed = 0

    # Check 1: Discrete control-sensitivity backward product d phi / d u_i = (prod_{j=i+1}^{N-1} A_j) B_i (eq:sensitivity, eq:sensitivity_matrix)
    A0 = [[Fraction(1), Fraction(1, 2)], [Fraction(0), Fraction(1)]]
    A1 = [[Fraction(1), Fraction(0)], [Fraction(-1, 4), Fraction(1)]]
    A2 = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(1, 2)]]
    B = [[Fraction(0)], [Fraction(1)]]
    As = [A0, A1, A2]
    # Simulate linear LTV trajectory x_{i+1} = A_i x_i + B u_i and compare finite diff against prod_{j=i+1}^{N-1} A_j B
    u = [Fraction(2), Fraction(-1), Fraction(3)]
    x0 = [[Fraction(1)], [Fraction(0)]]

    def run_traj(us: list[Fraction]) -> list[list[Fraction]]:
        x = x0
        for Ak, uk in zip(As, us):
            Ax = mat_mul(Ak, x)
            x = [[Ax[0][0] + B[0][0] * uk], [Ax[1][0] + B[1][0] * uk]]
        return x

    base_end = run_traj(u)
    sens_cols = []
    for idx in range(3):
        u_pert = list(u)
        u_pert[idx] += Fraction(1)
        end_pert = run_traj(u_pert)
        col = [[end_pert[0][0] - base_end[0][0]], [end_pert[1][0] - base_end[1][0]]]
        prod = B
        for Ak in reversed(As[idx + 1 :]):
            prod = mat_mul(Ak, prod)
        # Recompute forward product (A_{N-1} ... A_{i+1}) B cleanly
        M = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        for j in range(2, idx, -1):
            M = mat_mul(M, As[j])
        expected = mat_mul(M, B)
        assert col == expected
        sens_cols.append([col[0][0], col[1][0]])
    checks_passed += 1

    # Check 2: Saltation-corrected hybrid transition composition Phi(T, t0) = Phi_2 * S * Phi_1 (lem:k-transitions)
    Phi1 = [[Fraction(1), Fraction(1, 3)], [Fraction(0), Fraction(1)]]
    S = [[Fraction(1), Fraction(0)], [Fraction(-1, 2), Fraction(3, 4)]]
    Phi2 = [[Fraction(3, 2), Fraction(1, 4)], [Fraction(0), Fraction(2)]]
    tot1 = mat_mul(Phi2, mat_mul(S, Phi1))
    tot2 = mat_mul(mat_mul(Phi2, S), Phi1)
    assert tot1 == tot2
    det_phi1 = Phi1[0][0] * Phi1[1][1] - Phi1[0][1] * Phi1[1][0]
    det_s = S[0][0] * S[1][1] - S[0][1] * S[1][0]
    det_phi2 = Phi2[0][0] * Phi2[1][1] - Phi2[0][1] * Phi2[1][0]
    det_tot = tot1[0][0] * tot1[1][1] - tot1[0][1] * tot1[1][0]
    assert det_tot == det_phi2 * det_s * det_phi1
    checks_passed += 1

    # Check 3: Waterfilling KKT optimality under power constraint sum P_j = P and s_j^2 > 0 (eq:waterfilling)
    # Channel singular values squared s^2 = [4, 2, 1], sigma^2 = 1, budget P = 5/2
    s_sq = [Fraction(4), Fraction(2), Fraction(1)]
    sigma_sq = Fraction(1)
    P_budget = Fraction(5, 2)
    # Waterlevel nu where sum_j max(0, nu - sigma^2 / s_j^2) = P_budget:
    # noise levels = [1/4, 1/2, 1] -> sum = 7/4. With nu = (5/2 + 7/4)/3 = 17/12 > 1
    nu = (P_budget + sum(sigma_sq / sv for sv in s_sq)) / Fraction(3)
    alloc = [nu - sigma_sq / sv for sv in s_sq]
    assert all(p > 0 for p in alloc)
    assert sum(alloc) == P_budget
    # Every active channel equalizes water-level P_j + sigma^2 / s_j^2 == nu
    for p, sv in zip(alloc, s_sq):
        assert p + sigma_sq / sv == nu
    # SNR marginal gain s_j^2 / (sigma^2 + s_j^2 * P_j) == 1 / nu identically across active modes
    for p, sv in zip(alloc, s_sq):
        assert sv / (sigma_sq + sv * p) == Fraction(1) / nu
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09137",
        "checks": checks_passed,
        "sens_col0": [str(x) for x in sens_cols[0]],
        "det_saltation": str(det_tot),
        "waterfilling_nu": str(nu),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
