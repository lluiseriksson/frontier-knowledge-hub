#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07191 (Pais-Uhlenbeck Bi-Hamiltonian Clifford Algebra)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]

def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A))] for i in range(len(A))]

def mat_scale(A, c):
    f = Fraction(c)
    return [[x * f for x in row] for row in A]

def mat_T(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A))]

def mat_tr(A):
    return sum(A[i][i] for i in range(len(A)))

def mat_inv4(M):
    # Exact Gauss-Jordan inverse for 4x4 over Q
    A = [M[i][:] + [Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
    for col in range(4):
        piv = next(r for r in range(col, 4) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(4):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(8)]
    return [row[4:] for row in A]


I4 = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
Z4 = [[Fraction(0) for _ in range(4)] for _ in range(4)]

for w in [Fraction(1), Fraction(2), Fraction(3, 2)]:
    # Four Poisson structures from paper (eqs 166, 182, 315, 449) in basis (x, y, px, py)
    J1 = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(-1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(0), Fraction(0)],
    ]
    J2 = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
        [Fraction(-1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
    ]
    J3 = [
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    ]
    J4 = [
        [Fraction(0), Fraction(1) / w, Fraction(0), Fraction(0)],
        [-Fraction(1) / w, Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), -w],
        [Fraction(0), Fraction(0), w, Fraction(0)],
    ]
    # Degenerate flow Jacobian A: v = (px, -py, -w^2 x, w^2 y)
    A = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
        [-w * w, Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), w * w, Fraction(0), Fraction(0)],
    ]
    Gamma = mat_scale(mat_T(A), Fraction(1) / w)  # eq:Omega: Gamma = (1/w) A^T

    Js = [J1, J2, J3, J4]
    for J in Js:
        ok(mat_T(J) == mat_scale(J, -1), "J antisymmetric")
        ok(mat_add(mat_mul(A, J), mat_mul(J, mat_T(A))) == Z4, "eq:J compat A*J + J*A^T == 0")
    ok(mat_mul(A, A) == mat_scale(I4, -w * w), "A^2 == -omega^2 * I")
    ok(mat_mul(Gamma, Gamma) == mat_scale(I4, -1), "Gamma^2 == -I")

    # Recursion operators R_ij = J_j^{-1} J_i (eqs 327-329, 460)
    def R(i, j):
        return mat_mul(mat_inv4(Js[j - 1]), Js[i - 1])

    R12, R23, R13 = R(1, 2), R(2, 3), R(1, 3)
    R14, R24, R34 = R(1, 4), R(2, 4), R(3, 4)

    # Check exact Clifford squares eq 543, 460
    ok(mat_mul(R12, R12) == I4, "R12^2 = I")
    ok(mat_mul(R23, R23) == I4, "R23^2 = I")
    ok(mat_mul(R24, R24) == I4, "R24^2 = I")
    ok(mat_mul(R13, R13) == mat_scale(I4, -1), "R13^2 = -I")
    ok(mat_mul(R14, R14) == mat_scale(I4, -1), "R14^2 = -I")
    ok(mat_mul(R34, R34) == mat_scale(I4, -1), "R34^2 = -I")

    # Check factorizations eq:R a4 and eq:Omega:
    ok(R14 == mat_scale(mat_mul(R23, Gamma), -1), "R14 = -R23 * Gamma")
    ok(R24 == mat_scale(mat_mul(R13, Gamma), -1), "R24 = -R13 * Gamma")
    ok(R34 == mat_mul(R12, Gamma), "R34 = R12 * Gamma")
    ok(mat_mul(mat_mul(R12, R13), R14) == Gamma, "central R12*R13*R14 == Gamma")

    # Check trace form metric B_ij = (1/4) Tr(E_i E_j) == diag(+1, +1, +1, -1, -1, -1) eq:B
    Es = [R12, R23, R24, R13, R14, R34]
    expected_B = [1, 1, 1, -1, -1, -1]
    for a in range(6):
        for b in range(6):
            tr_val = mat_tr(mat_mul(Es[a], Es[b])) / 4
            ok(tr_val == (expected_B[a] if a == b else 0), f"trace metric B_{a}{b}")

    # Check Hamiltonian phase-space compatibility and Casimir eq:HL on concrete phase-space points!
    # Also check eq:Rg1, Rg3, Rg4, Rg2 quadratic identity R_g^2 - 2*c1*R_g + (c1^2 - c2)*I == 0
    for nu in [(Fraction(2), Fraction(1), Fraction(1), Fraction(1)),
               (Fraction(1), Fraction(2), Fraction(1), Fraction(1)),
               (Fraction(3), Fraction(0), Fraction(4), Fraction(0))]:
        nu1, nu2, nu3, nu4 = nu
        D = nu1**2 - nu2**2 + nu3**2 + nu4**2
        ok(D != 0, "invertible Poisson tensor combination")
        # R_g1 = (nu1*I - nu2*R12 + nu3*R13 + nu4*R14) / D
        Rg1 = mat_scale(mat_add(mat_sub(mat_scale(I4, nu1), mat_scale(R12, nu2)),
                                mat_add(mat_scale(R13, nu3), mat_scale(R14, nu4))), Fraction(1) / D)
        c1 = nu1 / D
        c2 = (nu2**2 - nu3**2 - nu4**2) / (D * D)
        rho2 = c1**2 - c2
        ok(rho2 == Fraction(1) / D, "exact rho^2 = 1/D determinant invariant")
        quad = mat_add(mat_sub(mat_mul(Rg1, Rg1), mat_scale(Rg1, 2 * c1)), mat_scale(I4, rho2))
        ok(quad == Z4, "exact Cayley-Hamilton quadratic relation R_g^2 - 2c1*R_g + rho^2*I = 0")
        # Check R_g1 == J_g^{-1} J1 explicitly!
        Jg = mat_add(mat_add(mat_scale(J1, nu1), mat_scale(J2, nu2)),
                     mat_add(mat_scale(J3, nu3), mat_scale(J4, nu4)))
        ok(Rg1 == mat_mul(mat_inv4(Jg), J1), "exact R_g1 == J_g^{-1} J1")

    # Verify so(2,1) Poisson brackets & Casimir H2^2 - H1^2 - H3^2 == H4^2 (eq:HL, eq:so21 brackets)
    for x, y, px, py in [(Fraction(1), Fraction(2), Fraction(3), Fraction(1)),
                         (Fraction(-2), Fraction(1, 2), Fraction(1), Fraction(4))]:
        H1 = (px**2 - py**2) / 2 + (w**2 * (x**2 - y**2)) / 2
        H2 = (px**2 + py**2) / 2 + (w**2 * (x**2 + y**2)) / 2
        H3 = -px * py + w**2 * x * y
        H4 = w * (x * py + y * px)  # H4 = -w*L/2 so H4^2 = w^2*L^2/4!
        ok(H2**2 - H1**2 - H3**2 == H4**2, "EXACT Casimir eq:HL: H2^2 - H1^2 - H3^2 == H4^2")
        # Gradients wrt (x, y, px, py) and check J1*grad(Hi) == J2*grad(H2) == ... == v!
        gH1 = [w**2 * x, -w**2 * y, px, -py]
        gH2 = [w**2 * x, w**2 * y, px, py]
        gH3 = [w**2 * y, w**2 * x, -py, -px]
        gH4 = [w * py, w * px, w * y, w * x]
        v_vec = [px, -py, -w**2 * x, w**2 * y]
        for J_mat, grad_vec in zip(Js, [gH1, gH2, gH3, gH4]):
            flow = [sum(J_mat[row][col] * grad_vec[col] for col in range(4)) for row in range(4)]
            ok(flow == v_vec, "exact bi-Hamiltonian flow match J_i * grad(H_i) == v")
        # Poisson brackets under J1: {H2, H3}_1 = grad(H2)^T J1 grad(H3) == -2*w*H4
        def pb1(gA, gB):
            return sum(gA[r] * sum(J1[r][c] * gB[c] for c in range(4)) for r in range(4))
        ok(pb1(gH2, gH3) == -2 * w * H4, "{H2, H3}_1 == -2w H4")
        ok(pb1(gH2, gH4) == 2 * w * H3, "{H2, H4}_1 == 2w H3")
        ok(pb1(gH3, gH4) == 2 * w * H2, "{H3, H4}_1 == 2w H2")

cert_payload = json.dumps({
    "arxiv": "2612.07191",
    "checks": checks,
    "module": "PaisUhlenbeckBihamiltonianCl",
    "slug": "pais_uhlenbeck_bihamiltonian_cl",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
