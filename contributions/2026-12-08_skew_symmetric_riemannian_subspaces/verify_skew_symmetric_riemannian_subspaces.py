"""Pure-stdlib exact rational matrix verifier for arXiv:2612.11446
Computing invariant subspaces of skew-symmetric matrices with Riemannian optimization.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def matmul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k, c = len(A), len(B), len(B[0])
    return [[sum(A[i][m] * B[m][j] for m in range(k)) for j in range(c)] for i in range(r)]


def transpose(A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def sym(A: list[list[Fraction]]) -> list[list[Fraction]]:
    At = transpose(A)
    return [[(A[i][j] + At[i][j]) / 2 for j in range(len(A[0]))] for i in range(len(A))]


def main() -> None:
    checks = 0

    # 1. Exact Real Spectral Decomposition (RSD) Omega = Q (J_2 tensor Sigma) Q^T on n=4 (2r=2 blocks):
    # Use rational orthogonal matrix Q = (1/5) * diag([[3,-4],[4,3]], [[5,12]/13...]) -> e.g. block Givens (3/5, 4/5) & (5/13, 12/13)
    Q = [
        [Fraction(3, 5), Fraction(-4, 5), Fraction(0), Fraction(0)],
        [Fraction(4, 5), Fraction(3, 5), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(5, 13), Fraction(-12, 13)],
        [Fraction(0), Fraction(0), Fraction(12, 13), Fraction(5, 13)],
    ]
    I4 = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
    assert matmul(transpose(Q), Q) == I4
    assert matmul(Q, transpose(Q)) == I4
    checks += 2

    # Block diagonal D = J_2 tensor diag(7, 3):
    s1, s2 = Fraction(7), Fraction(3)
    D = [
        [Fraction(0), -s1, Fraction(0), Fraction(0)],
        [s1, Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), -s2],
        [Fraction(0), Fraction(0), s2, Fraction(0)],
    ]
    Omega = matmul(matmul(Q, D), transpose(Q))
    # Verify exact skew-symmetry: Omega^T == -Omega!
    OmegaT = transpose(Omega)
    for i in range(4):
        for j in range(4):
            assert OmegaT[i][j] == -Omega[i][j]
            checks += 1

    # 2. Best rank-2 approximation truncating s2 -> 0 keeps V^* = first 2 cols of Q:
    V = [[Q[i][j] for j in range(2)] for i in range(4)]  # 4 x 2 Stiefel matrix V^T V = I_2
    I2 = [[Fraction(1 if i == j else 0) for j in range(2)] for i in range(2)]
    assert matmul(transpose(V), V) == I2
    Omega_par = matmul(matmul(transpose(V), Omega), V)
    Omega_rank2 = matmul(matmul(V, Omega_par), transpose(V))
    # Residual Omega - Omega_rank2 has squared Frobenius norm = 2 * s2^2 = 18!
    frob_sq = sum(
        (Omega[i][j] - Omega_rank2[i][j]) ** 2 for i in range(4) for j in range(4)
    )
    assert frob_sq == Fraction(2) * s2 * s2
    checks += 2

    # 3. Horizontal lift & Riemannian gradient formula (eq:grad):
    # grad_bar f(V) = -Omega V J + V sym(Omega_par J), J = J_2.
    # Verify tangent space condition: sym(V^T grad_bar f(V)) == 0 (orthogonal to vertical Stiefel fibers)!
    J2 = [[Fraction(0), Fraction(-1)], [Fraction(1), Fraction(0)]]
    term1 = matmul(Omega, matmul(V, J2))
    term2 = matmul(V, sym(matmul(Omega_par, J2)))
    grad = [[-term1[i][j] + term2[i][j] for j in range(2)] for i in range(4)]
    Vt_grad_sym = sym(matmul(transpose(V), grad))
    for i in range(2):
        for j in range(2):
            assert Vt_grad_sym[i][j] == Fraction(0)
            checks += 1

    # Horizontal lift equivariance under orthogonal M in O(2): xi_{VM} = xi_V M preserves V^T xi skew!
    M = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    assert matmul(transpose(M), M) == I2
    VM = matmul(V, M)
    grad_M = matmul(grad, M)
    assert sym(matmul(transpose(VM), grad_M)) == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    checks += 2

    payload = {
        "arxiv": "2612.11446",
        "checks": checks,
        "frob_sq_residual": str(frob_sq),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
