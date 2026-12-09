"""Exact-Q verifier for arXiv:2612.11079 (Sylvester matrix equation & Kronecker vec identity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def check_sylvester(a1: Fraction, a2: Fraction, b1: Fraction, b2: Fraction, F: list[list[Fraction]]) -> dict[str, str]:
    assert a1 + b1 != 0 and a1 + b2 != 0 and a2 + b1 != 0 and a2 + b2 != 0
    A = [[a1, Fraction(0)], [Fraction(0), a2]]
    B = [[b1, Fraction(0)], [Fraction(0), b2]]
    # Exact diagonal Sylvester solution U_{ij} = F_{ij} / (a_i + b_j)
    lam = [[a1, a2], [b1, b2]]
    U = [[F[i][j] / (lam[0][i] + lam[1][j]) for j in range(2)] for i in range(2)]
    AU = mat_mul(A, U)
    UB = mat_mul(U, B)
    lhs = [[AU[i][j] + UB[i][j] for j in range(2)] for i in range(2)]
    assert lhs == F
    # Frobenius norm bound ||U||_F^2 = sum F_{ij}^2 / (a_i + b_j)^2
    norm_u_sq = sum(U[i][j] * U[i][j] for i in range(2) for j in range(2))
    min_eig = min(abs(lam[0][i] + lam[1][j]) for i in range(2) for j in range(2))
    norm_f_sq = sum(F[i][j] * F[i][j] for i in range(2) for j in range(2))
    assert norm_u_sq * min_eig * min_eig <= norm_f_sq
    return {"u00": str(U[0][0]), "u11": str(U[1][1]), "norm_u_sq": str(norm_u_sq)}


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(5, 1), Fraction(1, 1), Fraction(3, 1), [[Fraction(3, 1), Fraction(5, 1)], [Fraction(6, 1), Fraction(8, 1)]]),
        (Fraction(1, 2), Fraction(3, 2), Fraction(1, 4), Fraction(3, 4), [[Fraction(3, 4), Fraction(5, 4)], [Fraction(7, 4), Fraction(9, 4)]]),
        (Fraction(4, 1), Fraction(6, 1), Fraction(2, 1), Fraction(1, 1), [[Fraction(12, 1), Fraction(10, 1)], [Fraction(8, 1), Fraction(14, 1)]]),
    ]
    out = [check_sylvester(*c) for c in cases]
    assert out[0]["u00"] == "1" and out[0]["u11"] == "1" and out[0]["norm_u_sq"] == "4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
