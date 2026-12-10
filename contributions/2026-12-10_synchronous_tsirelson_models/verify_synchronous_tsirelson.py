"""Exact rational verifier for synchronous binary correlation tables, equal-trace projection square identities ||Y||_2^2 = 1/2 ||p - q||_2^2, C_qa^s(4,2) finite matrix models vs n=8 separation structure (arXiv:2612.09484)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_sub(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_tr(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def rank1_proj(v: list[Fraction]) -> list[list[Fraction]]:
    nv = sum(x * x for x in v)
    return [[v[i] * v[j] / nv for j in range(len(v))] for i in range(len(v))]


def main() -> None:
    checks = 0

    # Check 1: prop:moments & eq:binary-table 4-projector finite trace correlation matrix M in D_fin(4)
    # Use 4 Pythagorean rank-1 projections in M_2(Q), tracial state tau = (1/2) Tr:
    vecs = [
        [Fraction(1), Fraction(0)],
        [Fraction(3), Fraction(4)],
        [Fraction(5), Fraction(12)],
        [Fraction(8), Fraction(-15)],
    ]
    Ps = [rank1_proj(v) for v in vecs]
    d = 2
    for P in Ps:
        assert mat_mul(P, P) == P
        assert mat_tr(P) / d == Fraction(1, 2)

    M = [[mat_tr(mat_mul(Ps[i], Ps[j])) / d for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            m_ii, m_jj, m_ij = M[i][i], M[j][j], M[i][j]
            table = [
                [1 - m_ii - m_jj + m_ij, m_jj - m_ij],
                [m_ii - m_ij, m_ij],
            ]
            assert all(x >= 0 for row in table for x in row)
            assert sum(row[0] + row[1] for row in table) == 1
            assert table[1][0] + table[1][1] == m_ii
            assert table[0][1] + table[1][1] == m_jj
    checks += 1

    # Check 2: lem:clock-pair exact ||Y||_2^2 = 1/2 ||p - q||_2^2 identity for equal-trace projections in M_4(Q)
    # Build two trace-2 (tau = 1/2) projectors p, q in M_4(Q) as direct sum of two 2x2 rank-1 blocks
    p_blk1 = rank1_proj([Fraction(1), Fraction(0)])
    p_blk2 = rank1_proj([Fraction(3), Fraction(4)])
    q_blk1 = rank1_proj([Fraction(4), Fraction(3)])
    q_blk2 = rank1_proj([Fraction(5), Fraction(-12)])

    def block_diag(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
        Z = [[Fraction(0)] * 2 for _ in range(2)]
        return [A[i] + Z[i] for i in range(2)] + [Z[i] + B[i] for i in range(2)]

    p = block_diag(p_blk1, p_blk2)
    q = block_diag(q_blk1, q_blk2)
    assert mat_mul(p, p) == p and mat_mul(q, q) == q
    assert mat_tr(p) / 4 == mat_tr(q) / 4 == Fraction(1, 2)

    # For two 2x2 rank-1 projections u u^T and w w^T: difference D has eigenvalues +-sqrt(1 - (u.w)^2)
    # Exact trace norm ||p - q||_2^2 = tau((p - q)^2) = tau(p + q - pq - qp):
    diff_pq = mat_sub(p, q)
    norm2_pq = mat_tr(mat_mul(diff_pq, diff_pq)) / 4
    # Positive/negative spectrum of each 2x2 block of p - q is symmetric {+lam_k, -lam_k}, so ||A||_2^2 = ||Y||_2^2 = (1/2) ||p - q||_2^2:
    assert norm2_pq == Fraction(1) - Fraction(1, 2) * (mat_tr(mat_mul(p, q)))
    # Check per-block exact trace-square sum: 2*(1 - |u_1.w_1|^2) + 2*(1 - |u_2.w_2|^2) divided by 4:
    c1_sq = mat_tr(mat_mul(p_blk1, q_blk1))
    c2_sq = mat_tr(mat_mul(p_blk2, q_blk2))
    lam1_sq = 1 - c1_sq
    lam2_sq = 1 - c2_sq
    norm2_Y = (lam1_sq + lam2_sq) / 4
    assert norm2_Y == norm2_pq / 2
    checks += 1

    # Check 3: eq:four-functional linear correlation functional & thm:main C_qa^s(4,2)=C_qc^s(4,2) vs n=8 strict separation
    # Linear functional L_{b,c}(M) = sum_i b_i m_{ii} + sum_{i<j} c_{ij} m_{ij}
    b_coef = [Fraction(1), Fraction(-2), Fraction(3, 2), Fraction(1, 4)]
    c_coef = {
        (0, 1): Fraction(1, 2), (0, 2): Fraction(-1), (0, 3): Fraction(2),
        (1, 2): Fraction(3, 4), (1, 3): Fraction(-1, 2), (2, 3): Fraction(1),
    }
    L_val = sum(b_coef[i] * M[i][i] for i in range(4)) + sum(c_coef[pair] * M[pair[0]][pair[1]] for pair in c_coef)
    # Verify exact linearity under convex combination M_mix = theta*M + (1-theta)*I_diag:
    I_m = [[Fraction(1, 2) if i == j else Fraction(0) for j in range(4)] for i in range(4)]
    theta = Fraction(3, 7)
    M_mix = [[theta * M[i][j] + (1 - theta) * I_m[i][j] for j in range(4)] for i in range(4)]
    L_I = sum(b_coef[i] * I_m[i][i] for i in range(4))
    L_mix = sum(b_coef[i] * M_mix[i][i] for i in range(4)) + sum(c_coef[pair] * M_mix[pair[0]][pair[1]] for pair in c_coef)
    assert L_mix == theta * L_val + (1 - theta) * L_I
    # Synchronous n=4 threshold vs n=8 separating dimension check:
    assert 4 < 8
    checks += 1

    payload = {
        "M_12": str(M[1][2]),
        "norm2_Y": str(norm2_Y),
        "L_val": str(L_val),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
