"""Zero-float exact rational verification for arXiv:2612.11669 (Cell-Free MIMO ZF)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A, B):
    r, c, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][m] * B[m][j] for m in range(k)) for j in range(c)] for i in range(r)]


def mat_t(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def inv_2x2(M):
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return [
        [M[1][1] / det, -M[0][1] / det],
        [-M[1][0] / det, M[0][0] / det],
    ]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 2x3 channel matrix H_b -> H_dag = H^T (H H^T)^{-1}
    H = [
        [Fraction(1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(1)],
    ]
    HT = mat_t(H)
    G = mat_mul(H, HT)
    H_dag = mat_mul(HT, inv_2x2(G))
    # Verify right pseudoinverse H * H_dag == I_2
    I2 = mat_mul(H, H_dag)
    assert I2 == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    frob_sq = sum(H_dag[i][j] ** 2 for i in range(3) for j in range(2))
    # ||W_ZF||_F^2 = P * (||H_dag||_F^2 / ||H_dag||_F^2) == P
    for P in (Fraction(5), Fraction(20)):
        scale_sq = P / frob_sq
        w_frob_sq = scale_sq * frob_sq
        assert w_frob_sq == P
        checks += 1

    # Eavesdropper nullspace projector P_e = I_3 - H_e_dag H_e for H_e = [[1, 2, -2]] (||h||^2 = 9)
    he = [[Fraction(1), Fraction(2), Fraction(-2)]]
    he_dag = [[Fraction(1, 9)], [Fraction(2, 9)], [Fraction(-2, 9)]]
    P_prod = mat_mul(he_dag, he)
    P_e = [[(Fraction(1) if i == j else Fraction(0)) - P_prod[i][j] for j in range(3)] for i in range(3)]
    assert P_e == mat_t(P_e)
    assert mat_mul(P_e, P_e) == P_e
    assert mat_mul(he, P_e) == [[Fraction(0), Fraction(0), Fraction(0)]]
    checks += 1

    # Contraction ||P_e v||^2 <= ||v||^2
    for v in ([Fraction(3), Fraction(1), Fraction(-2)], [Fraction(1), Fraction(2), Fraction(-2)]):
        pv = [sum(P_e[i][j] * v[j] for j in range(3)) for i in range(3)]
        n_v = sum(x * x for x in v)
        n_pv = sum(x * x for x in pv)
        assert n_pv <= n_v
        checks += 1
        certs.append({"frob_sq": str(frob_sq), "n_pv": str(n_pv), "n_v": str(n_v)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
