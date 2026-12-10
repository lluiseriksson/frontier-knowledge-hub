"""Exact rational verifier for distributed attention normalization, DDP gradient-averaging invariance, assembly adjoint duality, and Pythagorean SO(3) force equivariance (arXiv:2612.09504)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def mat_vec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [dot(row, v) for row in M]


def mat_T(M: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[M[j][i] for j in range(len(M))] for i in range(len(M[0]))]


def main() -> None:
    checks = 0

    # Check 1: eq:attn distributed edge attention normalization across P=3 ranks & exact Jacobian shift invariance
    weights_by_rank = [
        [(Fraction(1, 2), Fraction(3)), (Fraction(1, 4), Fraction(-1))],
        [(Fraction(3, 5), Fraction(2)), (Fraction(2, 5), Fraction(4))],
        [(Fraction(1, 3), Fraction(-2))],
    ]
    z_ranks = [sum(w for w, _ in r) for r in weights_by_rank]
    t_ranks = [sum(w * v for w, v in r) for r in weights_by_rank]
    Z_i = sum(z_ranks)
    m_i = sum(t_ranks) / Z_i
    all_pairs = [pair for r in weights_by_rank for pair in r]
    m_global = sum(w * v for w, v in all_pairs) / sum(w for w, _ in all_pairs)
    assert m_i == m_global
    # Softmax Jacobian row partial m_i / partial s_e = p_e (v_e - m_i), where p_e = w_e / Z_i:
    grads = [(w / Z_i) * (v - m_i) for w, v in all_pairs]
    # Uniform logit shift ds_e = c leaves m_i strictly invariant => sum grads == 0:
    assert sum(grads) == 0
    checks += 1

    # Check 2: eq:method-ddp uneven graph-parallel gradient averaging & eq:app-assembly-adjoint duality
    P = 3
    rank_losses = [
        [Fraction(3, 2), Fraction(5, 4)],
        [Fraction(7, 3)],
        [Fraction(1), Fraction(11, 6), Fraction(1, 2)],
    ]
    B = sum(len(g) for g in rank_losses)
    ddp_avg = Fraction(1, P) * sum(Fraction(P, B) * sum(g) for g in rank_losses)
    global_avg = sum(val for g in rank_losses for val in g) / B
    assert ddp_avg == global_avg

    # Assembly operator M_r adjoint duality: sum_q <A_q, sum_r M_r dY_r> == sum_r <M_r^T sum_q A_q, dY_r>
    A_qs = [[Fraction(2), Fraction(-1)], [Fraction(3), Fraction(4)]]
    M_rs = [
        [[Fraction(1), Fraction(0)], [Fraction(2), Fraction(-1)]],
        [[Fraction(-1), Fraction(3)], [Fraction(1), Fraction(2)]],
    ]
    dY_rs = [[Fraction(5, 2), Fraction(-1, 3)], [Fraction(1, 4), Fraction(2)]]
    assembled = [sum(mat_vec(M_rs[r], dY_rs[r])[i] for r in range(2)) for i in range(2)]
    lhs_adj = sum(dot(Aq, assembled) for Aq in A_qs)
    A_sum = [sum(Aq[i] for Aq in A_qs) for i in range(2)]
    rhs_adj = sum(dot(mat_vec(mat_T(M_rs[r]), A_sum), dY_rs[r]) for r in range(2))
    assert lhs_adj == rhs_adj
    checks += 1

    # Check 3: Exact Pythagorean SO(3) force equivariance F(R X + t) . (R dx) = F(X) . dx
    R = [
        [Fraction(3, 7), Fraction(6, 7), Fraction(-2, 7)],
        [Fraction(-2, 7), Fraction(3, 7), Fraction(6, 7)],
        [Fraction(6, 7), Fraction(-2, 7), Fraction(3, 7)],
    ]
    I3 = [[Fraction(1) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
    RTR = [[dot(mat_T(R)[i], mat_T(R)[j]) for j in range(3)] for i in range(3)]
    assert RTR == I3
    t_shift = [Fraction(5), Fraction(-3), Fraction(2)]

    # Pairwise central force U = (1/2) sum_{a<b} (||x_a - x_b||^2 - 1)^2 (smooth scalar polynomial potential -> rational forces!)
    X = [
        [Fraction(1), Fraction(0), Fraction(2)],
        [Fraction(-1), Fraction(2), Fraction(1)],
        [Fraction(0), Fraction(-1), Fraction(-2)],
    ]

    def forces(pts: list[list[Fraction]]) -> list[list[Fraction]]:
        F = [[Fraction(0)] * 3 for _ in range(len(pts))]
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                diff = [pts[a][k] - pts[b][k] for k in range(3)]
                r2 = dot(diff, diff)
                # -dU_{ab}/dx_a = -4 * (r2 - 1) * (x_a - x_b)
                fac = -4 * (r2 - 1)
                for k in range(3):
                    F[a][k] += fac * diff[k]
                    F[b][k] -= fac * diff[k]
        return F

    X_rot = [[mat_vec(R, pt)[k] + t_shift[k] for k in range(3)] for pt in X]
    F_X = forces(X)
    F_rot = forces(X_rot)
    # Force equivariance F_rot[i] == R * F_X[i], zero net force, and invariant inner product F . dx:
    assert all(F_rot[i] == mat_vec(R, F_X[i]) for i in range(3))
    assert [sum(F_X[i][k] for i in range(3)) for k in range(3)] == [0, 0, 0]
    dx = [Fraction(1, 2), Fraction(-1, 3), Fraction(2, 5)]
    assert dot(F_rot[0], mat_vec(R, dx)) == dot(F_X[0], dx)
    checks += 1

    payload = {
        "m_i": str(m_i),
        "ddp_avg": str(ddp_avg),
        "lhs_adj": str(lhs_adj),
        "work_0": str(dot(F_X[0], dx)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
