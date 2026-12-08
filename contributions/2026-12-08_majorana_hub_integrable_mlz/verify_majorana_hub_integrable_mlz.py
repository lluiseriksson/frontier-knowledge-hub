#!/usr/bin/env python3
"""Exact integer/Q(i) verifier for arXiv:2612.07973 (Majorana Hub Integrable MLZ)."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


# Exact rational complex (Q[i]) 8x8 matrix arithmetic for N=2 (2N+2 = 6 Majoranas => Clifford rep dim = 2^3 = 8)
C = tuple[Fraction, Fraction]  # (re, im)


def c_add(a: C, b: C) -> C:
    return (a[0] + b[0], a[1] + b[1])


def c_sub(a: C, b: C) -> C:
    return (a[0] - b[0], a[1] - b[1])


def c_mul(a: C, b: C) -> C:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_scale(k: Fraction, a: C) -> C:
    return (k * a[0], k * a[1])


def m_mul(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    n = len(A)
    Z = (Fraction(0), Fraction(0))
    return [[sum_c([c_mul(A[i][k], B[k][j]) for k in range(n)]) for j in range(n)] for i in range(n)]


def sum_c(xs: list[C]) -> C:
    r = Fraction(0)
    im = Fraction(0)
    for a, b in xs:
        r += a
        im += b
    return (r, im)


def m_add(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    n = len(A)
    return [[c_add(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def m_sub(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    n = len(A)
    return [[c_sub(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def m_scale(k: Fraction, A: list[list[C]]) -> list[list[C]]:
    return [[c_scale(k, x) for x in row] for row in A]


def m_is_zero(A: list[list[C]]) -> bool:
    Z = (Fraction(0), Fraction(0))
    return all(x == Z for row in A for x in row)


def kron(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    na, nb = len(A), len(B)
    out = []
    for i in range(na):
        for k in range(nb):
            row = []
            for j in range(na):
                for l in range(nb):
                    row.append(c_mul(A[i][j], B[k][l]))
            out.append(row)
    return out


def paulis() -> tuple[list[list[C]], list[list[C]], list[list[C]], list[list[C]]]:
    Z = (Fraction(0), Fraction(0))
    O = (Fraction(1), Fraction(0))
    N = (Fraction(-1), Fraction(0))
    I_c = (Fraction(0), Fraction(1))
    NI_c = (Fraction(0), Fraction(-1))
    I2 = [[O, Z], [Z, O]]
    X2 = [[Z, O], [O, Z]]
    Y2 = [[Z, NI_c], [I_c, Z]]
    Z2 = [[O, Z], [Z, N]]
    return I2, X2, Y2, Z2


def build_6_majoranas() -> list[list[list[C]]]:
    I2, X2, Y2, Z2 = paulis()
    # Jordan-Wigner for 3 complex fermions -> 6 Hermitian Majoranas on 8x8 space
    g1 = kron(kron(X2, I2), I2)
    g2 = kron(kron(Y2, I2), I2)
    g3 = kron(kron(Z2, X2), I2)
    g4 = kron(kron(Z2, Y2), I2)
    g5 = kron(kron(Z2, Z2), X2)
    g6 = kron(kron(Z2, Z2), Y2)
    return [g1, g2, g3, g4, g5, g6]


def comm(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    return m_sub(m_mul(A, B), m_mul(B, A))


def main() -> int:
    gammas = build_6_majoranas()
    I8 = [[(Fraction(1 if i == j else 0), Fraction(0)) for j in range(8)] for i in range(8)]
    # 1. Verify Clifford anticommutation {eta_a, eta_b} = 2 * delta_{ab} * I_8
    for a in range(6):
        for b in range(6):
            anti = m_add(m_mul(gammas[a], gammas[b]), m_mul(gammas[b], gammas[a]))
            target = m_scale(Fraction(2 if a == b else 0), I8)
            assert anti == target

    # Assign c0, gamma0, gamma1, gamma2, gamma3, gamma4 (N=2 sites)
    c0, g0, g1, g2, g3, g4 = gammas
    b1, b2 = Fraction(2), Fraction(3)
    gg1, gg2 = Fraction(5, 2), Fraction(7, 3)
    I_unit = (Fraction(0), Fraction(1))

    def i_mul(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
        P = m_mul(A, B)
        return [[c_mul(I_unit, x) for x in row] for row in P]

    A1 = m_scale(b1, i_mul(g3, g1))
    A2 = m_scale(b2, i_mul(g4, g2))
    D1 = i_mul(c0, g1)
    D2 = i_mul(c0, g2)
    D0 = i_mul(c0, g0)
    V1 = m_scale(Fraction(1) / b1, i_mul(g3, g0))
    V2 = m_scale(Fraction(1) / b2, i_mul(g4, g0))

    # 2. Check Eq. (5) & Eq. (24): squares and D_j D_0 = A_j V_j, D_0 V_j = -(1/beta_j^2) A_j D_j
    assert m_mul(A1, A1) == m_scale(b1 * b1, I8)
    assert m_mul(A2, A2) == m_scale(b2 * b2, I8)
    assert m_mul(D1, D1) == I8 and m_mul(D0, D0) == I8
    assert m_mul(V1, V1) == m_scale(Fraction(1) / (b1 * b1), I8)
    assert m_mul(D1, D0) == m_mul(A1, V1)
    assert m_mul(D2, D0) == m_mul(A2, V2)
    assert m_mul(D0, V1) == m_scale(-Fraction(1) / (b1 * b1), m_mul(A1, D1))
    assert m_mul(D0, V2) == m_scale(-Fraction(1) / (b2 * b2), m_mul(A2, D2))

    # 3. Construct N=2 integrable MLZ operators (P_0, K_{00}, F_0, W, S)
    P0 = m_add(m_scale(gg1, D1), m_scale(gg2, D2))
    K00 = m_add(A1, A2)
    F0 = D0
    W = m_add(m_scale(gg1, V1), m_scale(gg2, V2))
    S = m_add(m_scale(Fraction(1) / (b1 * b1), A1), m_scale(Fraction(1) / (b2 * b2), A2))

    # Verify all integrability conditions (Eq. 10-12 / Eq. 18-20) on rational times tau_1, tau_2!
    assert m_is_zero(comm(P0, W))
    assert m_is_zero(comm(K00, F0))
    assert m_is_zero(m_add(comm(F0, m_scale(Fraction(-1), W)), comm(P0, S)))
    assert m_is_zero(m_add(comm(K00, m_scale(Fraction(-1), W)), comm(P0, F0)))

    for t1, t2 in [(Fraction(1, 3), Fraction(5, 7)), (Fraction(-2), Fraction(3, 4))]:
        H1 = m_add(P0, m_add(m_scale(t1, K00), m_scale(t2, F0)))
        H2 = m_add(m_scale(Fraction(-1), W), m_add(m_scale(t1, F0), m_scale(t2, S)))
        assert m_is_zero(comm(H1, H2))
        X = m_mul(D0, m_mul(A1, A2))
        assert m_is_zero(comm(H1, X)) and m_is_zero(comm(H2, X))
        assert m_mul(X, X) == m_scale((b1 * b2) ** 2, I8)

    summary = {"N": 2, "hilbert_dim": 8, "commutator_checks": "all_zero"}
    digest = hashlib.sha256(
        json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
