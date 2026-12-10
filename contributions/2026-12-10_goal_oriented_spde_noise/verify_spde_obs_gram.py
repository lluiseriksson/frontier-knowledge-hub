"""Exact rational matrix/projector verifier for goal-oriented SPDE noise observation, tangent Gram recursion, and perturbation stability (arXiv:2612.09571)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k, c = len(A), len(B), len(B[0])
    return [[sum(A[i][m] * B[m][j] for m in range(k)) for j in range(c)] for i in range(r)]


def mat_T(A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def trace(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def main() -> None:
    checks = 0

    # Check 1: eq:tangent_recursion & eq:sensitivity_Gram_matrix ||J v||_2^2 == v^T H v identically
    # Discrete m=2 steps, d=2 noise per step (p = 4 total noise coordinates), state dim n=2
    A0 = [[Fraction(1, 2), Fraction(1, 4)], [Fraction(0), Fraction(2, 3)]]
    A1 = [[Fraction(3, 4), Fraction(-1, 4)], [Fraction(1, 3), Fraction(1, 2)]]
    B0 = [[Fraction(1), Fraction(0)], [Fraction(1, 2), Fraction(1)]]
    B1 = [[Fraction(0), Fraction(1)], [Fraction(-1, 2), Fraction(1, 2)]]
    E0 = [[Fraction(1), Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(1), Fraction(0), Fraction(0)]]
    E1 = [[Fraction(0), Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0), Fraction(1)]]
    R1 = mat_mul(B0, E0)  # R0=0 => R1 = A0*0 + B0*E0
    R2 = [[mat_mul(A1, R1)[i][j] + mat_mul(B1, E1)[i][j] for j in range(4)] for i in range(2)]
    S1 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(2)]]
    S2 = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(1)]]
    w1, w2 = Fraction(1, 2), Fraction(1)
    # Build Gram H = w1 R1^T S1^T S1 R1 + w2 R2^T S2^T S2 R2
    J1 = mat_mul(S1, R1)
    J2 = mat_mul(S2, R2)
    H1 = mat_mul(mat_T(J1), J1)
    H2 = mat_mul(mat_T(J2), J2)
    H = [[w1 * H1[i][j] + w2 * H2[i][j] for j in range(4)] for i in range(4)]
    for v_raw in [[1, 0, 2, -1], [0, 3, -1, 2], [2, -1, 1, 1]]:
        v = [[Fraction(x)] for x in v_raw]
        j1v = mat_mul(J1, v)
        j2v = mat_mul(J2, v)
        norm_sq = w1 * sum(r[0] ** 2 for r in j1v) + w2 * sum(r[0] ** 2 for r in j2v)
        quad = mat_mul(mat_mul(mat_T(v), H), v)[0][0]
        assert norm_sq == quad and quad >= 0
    checks += 1

    # Check 2: eq:column_space tr(Q H Q) == tr(H Q) == tr(H) - tr(U^T H U) for orthogonal projector P = U U^T
    # Orthonormal U in R^{4 x 2} from exact 3-4-5 triples in disjoint coordinate blocks
    U = [
        [Fraction(3, 5), Fraction(0)],
        [Fraction(4, 5), Fraction(0)],
        [Fraction(0), Fraction(5, 13)],
        [Fraction(0), Fraction(12, 13)],
    ]
    UtU = mat_mul(mat_T(U), U)
    assert UtU == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    P = mat_mul(U, mat_T(U))
    assert mat_mul(P, P) == P
    Q = [[(Fraction(1) if i == j else Fraction(0)) - P[i][j] for j in range(4)] for i in range(4)]
    tr_QHQ = trace(mat_mul(Q, mat_mul(H, Q)))
    tr_HQ = trace(mat_mul(H, Q))
    tr_H = trace(H)
    tr_UtHU = trace(mat_mul(mat_T(U), mat_mul(H, U)))
    assert tr_QHQ == tr_HQ == tr_H - tr_UtHU
    assert tr_QHQ >= 0
    checks += 1

    # Check 3: lem:info (conditional-mean L^2 Pythagorean identity) & th:stability (0 <= E <= 2*b*delta)
    # Discrete 4-point probability space weighted by q_k where Z is a partition ({0,1}, {2,3})
    q = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    y_vals = [Fraction(3), Fraction(5), Fraction(-1), Fraction(7)]
    g_star = [Fraction(4), Fraction(4), Fraction(3), Fraction(3)]  # conditional expectation on {0,1} and {2,3}
    g_cand = [Fraction(9, 2), Fraction(9, 2), Fraction(2), Fraction(2)] # measurable in Z
    lhs_l2 = sum(q[k] * ((y_vals[k] - g_cand[k]) ** 2) for k in range(4))
    irred = sum(q[k] * ((y_vals[k] - g_star[k]) ** 2) for k in range(4))
    excess = sum(q[k] * ((g_star[k] - g_cand[k]) ** 2) for k in range(4))
    assert lhs_l2 == irred + excess
    # Sensitivity perturbation check with delta = 1/10, b = 2
    b_rank, delta = 2, Fraction(1, 10)
    H_pert = [[H[i][j] + (Fraction(1, 20) if i == j else Fraction(0)) for j in range(4)] for i in range(4)]
    # Check ||H_pert - H||_F <= sqrt(4)/20 = 1/10 <= delta, and tr diff bound <= 2*b*delta
    diff_tr = abs(trace(mat_mul(H_pert, Q)) - tr_HQ)
    assert diff_tr <= 2 * b_rank * delta
    checks += 1

    payload = {
        "paper": "arXiv:2612.09571",
        "checks": checks,
        "tr_H": str(tr_H),
        "tr_QHQ": str(tr_QHQ),
        "l2_excess": str(excess),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
