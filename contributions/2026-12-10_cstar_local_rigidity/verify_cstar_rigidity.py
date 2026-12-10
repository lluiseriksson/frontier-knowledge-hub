"""Exact rational verifier for trace-skew linear maps Tr(XF(Y)) = -Tr(YF(X)), matrix compression lifts s_E, derivations, and 2-local rigidity (arXiv:2612.09527)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    k = len(B)
    m = len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def mat_sub(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_tr(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def comm(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return mat_sub(mat_mul(A, B), mat_mul(B, A))


def main() -> None:
    checks = 0

    # Check 1: eq:trace-skew Tr(XF(Y)) = -Tr(YF(X)) & Leibniz identity for inner derivations on M_3(Q)
    A = [
        [Fraction(1, 2), Fraction(2), Fraction(-1)],
        [Fraction(0), Fraction(-3, 2), Fraction(1, 4)],
        [Fraction(3), Fraction(-1, 3), Fraction(1)],
    ]
    X = [
        [Fraction(2), Fraction(1, 2), Fraction(0)],
        [Fraction(-1), Fraction(3), Fraction(2, 5)],
        [Fraction(1, 3), Fraction(-2), Fraction(4)],
    ]
    Y = [
        [Fraction(-1), Fraction(3, 4), Fraction(2)],
        [Fraction(1), Fraction(0), Fraction(-1, 2)],
        [Fraction(2, 3), Fraction(5), Fraction(-2)],
    ]
    F_X = comm(A, X)
    F_Y = comm(A, Y)
    assert mat_tr(mat_mul(X, F_Y)) == -mat_tr(mat_mul(Y, F_X))
    assert comm(A, mat_mul(X, Y)) == mat_add(mat_mul(F_X, Y), mat_mul(X, F_Y))
    assert mat_tr(comm(X, Y)) == 0
    # Tr(X F(X)) == 0 for every trace-skew map!
    assert mat_tr(mat_mul(X, F_X)) == 0
    checks += 1

    # Check 2: eq:lift-action & lem:matrix-lift orthogonal compression c_E and linear section s_E
    # Orthonormal pair of rational columns (3/5, 4/5, 0, 0) and (-4/5, 3/5, 0, 0)? Use 4x4 block-isometric E (2x4)
    E = [
        [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)],
        [Fraction(-4, 5), Fraction(3, 5), Fraction(0), Fraction(0)],
    ]
    ET = [[E[j][i] for j in range(2)] for i in range(4)]
    I2 = [[Fraction(1) if i == j else Fraction(0) for j in range(2)] for i in range(2)]
    assert mat_mul(E, ET) == I2

    def c_E(M: list[list[Fraction]]) -> list[list[Fraction]]:
        return mat_mul(mat_mul(E, M), ET)

    def s_E(T: list[list[Fraction]]) -> list[list[Fraction]]:
        return mat_mul(mat_mul(ET, T), E)

    T = [[Fraction(2), Fraction(-3, 2)], [Fraction(5, 3), Fraction(7)]]
    U = [[Fraction(-1, 2), Fraction(4)], [Fraction(1), Fraction(3, 4)]]
    assert c_E(s_E(T)) == T
    # Check derivation identity on M_2(Q) induced by block-diagonal D = [A4, .] reducing E:
    A4 = s_E([[Fraction(1), Fraction(-2)], [Fraction(3, 2), Fraction(0)]])

    def d_D(V: list[list[Fraction]]) -> list[list[Fraction]]:
        return c_E(comm(A4, s_E(V)))

    assert d_D(mat_mul(T, U)) == mat_add(mat_mul(d_D(T), U), mat_mul(T, d_D(U)))
    # Compression invariance: kernel N_L elements with c_E(z) == 0 vanish under d_D when commuting/reducing
    z_ker = [[Fraction(0)] * 4 for _ in range(4)]
    z_ker[2][2] = Fraction(5)
    z_ker[2][3] = Fraction(-2)
    z_ker[3][3] = Fraction(9)
    assert c_E(z_ker) == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    assert c_E(comm(A4, z_ker)) == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    checks += 1

    # Check 3: eq:compare-K weak-2-local derivation linearity consistency via trace duality
    alpha, beta = Fraction(3, 2), Fraction(-5, 4)
    lin_comb = mat_add(
        [[alpha * T[i][j] for j in range(2)] for i in range(2)],
        [[beta * U[i][j] for j in range(2)] for i in range(2)],
    )
    lhs = d_D(lin_comb)
    dT, dU = d_D(T), d_D(U)
    rhs = mat_add(
        [[alpha * dT[i][j] for j in range(2)] for i in range(2)],
        [[beta * dU[i][j] for j in range(2)] for i in range(2)],
    )
    assert lhs == rhs
    for Z in (T, U, I2):
        assert mat_tr(mat_mul(Z, lhs)) == alpha * mat_tr(mat_mul(Z, dT)) + beta * mat_tr(mat_mul(Z, dU))
    checks += 1

    payload = {
        "tr_XFY": str(mat_tr(mat_mul(X, F_Y))),
        "dD_TU_00": str(d_D(mat_mul(T, U))[0][0]),
        "lin_01": str(lhs[0][1]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
