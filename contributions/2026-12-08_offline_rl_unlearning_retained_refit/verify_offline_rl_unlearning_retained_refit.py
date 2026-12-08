"""Zero-float exact rational verification for arXiv:2612.11626 (RL Unlearning LSTD)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def solve_2x2(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return [
        (A[1][1] * b[0] - A[0][1] * b[1]) / det,
        (-A[1][0] * b[0] + A[0][0] * b[1]) / det,
    ]


def mat_sub(X: list[list[Fraction]], Y: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[X[i][j] - Y[i][j] for j in range(2)] for i in range(2)]


def mat_vec(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    gamma = Fraction(9, 10)
    lam = Fraction(1, 2)
    transitions = [
        ((Fraction(1), Fraction(0)), (Fraction(1, 2), Fraction(1, 2)), Fraction(2)),
        ((Fraction(0), Fraction(1)), (Fraction(1, 3), Fraction(2, 3)), Fraction(-1)),
        ((Fraction(1), Fraction(1)), (Fraction(1, 4), Fraction(3, 4)), Fraction(3)),
        ((Fraction(2), Fraction(-1)), (Fraction(1), Fraction(0)), Fraction(1)),
    ]
    forget_idx = {2, 3}

    def accum(idxs):
        A = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        b = [Fraction(0), Fraction(0)]
        for idx in idxs:
            p, pn, r = transitions[idx]
            diff = [p[j] - gamma * pn[j] for j in range(2)]
            for i in range(2):
                b[i] += p[i] * r
                for j in range(2):
                    A[i][j] += p[i] * diff[j]
        return A, b

    A_D, b_D = accum(range(len(transitions)))
    A_F, b_F = accum(forget_idx)
    A_r_scratch, b_r_scratch = accum([i for i in range(len(transitions)) if i not in forget_idx])
    A_r_sub = mat_sub(A_D, A_F)
    b_r_sub = [b_D[i] - b_F[i] for i in range(2)]
    assert A_r_scratch == A_r_sub and b_r_scratch == b_r_sub
    checks += 1

    A_D_bar = [[A_D[i][j] + (lam if i == j else 0) for j in range(2)] for i in range(2)]
    A_r_bar = [[A_r_sub[i][j] + (lam if i == j else 0) for j in range(2)] for i in range(2)]
    w = solve_2x2(A_D_bar, b_D)
    w_r = solve_2x2(A_r_bar, b_r_sub)

    # Two-factor identity: A_r_bar (w_r - w) == A_F w - b_F
    lhs = mat_vec(A_r_bar, [w_r[i] - w[i] for i in range(2)])
    Aw_F = mat_vec(A_F, w)
    rhs = [Aw_F[i] - b_F[i] for i in range(2)]
    assert lhs == rhs
    checks += 1
    certs.append({"w_r0": str(w_r[0]), "w_r1": str(w_r[1])})

    # Suppression distance bound: ||w_tilde - w_r|| * ||u_F|| >= |B_F(w_r) - B_F(w_tilde)|
    uF = [Fraction(3), Fraction(4)]  # ||u_F||^2 = 25
    tau = Fraction(1, 2)
    B_wr = uF[0] * w_r[0] + uF[1] * w_r[1]
    w_tilde = [Fraction(0), Fraction(0)]
    B_wt = uF[0] * w_tilde[0] + uF[1] * w_tilde[1]
    assert B_wt <= tau
    dw_sq = (w_tilde[0] - w_r[0]) ** 2 + (w_tilde[1] - w_r[1]) ** 2
    uF_sq = uF[0] ** 2 + uF[1] ** 2
    assert dw_sq * uF_sq >= (B_wr - tau) ** 2
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
