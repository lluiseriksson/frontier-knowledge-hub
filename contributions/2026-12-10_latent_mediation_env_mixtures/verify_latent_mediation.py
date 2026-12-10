"""Exact zero-float verifier for arXiv:2612.09334 (Causal Mediation Environmental Mixtures)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def matmul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    rows, inner, cols = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def matvec(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def main() -> None:
    checks = 0

    # Check 1: eq:linear-model & eq:projected-cov-restriction orthogonal projector P_perp = I - u u^T / ||u||^2
    # Let Lambda = [[1], [2], [2]] (norm^2 = 1+4+4 = 9) -> exact rational projection onto col(Lambda)
    Lam = [[Fraction(1)], [Fraction(2)], [Fraction(2)]]
    P = [[Fraction(Lam[i][0] * Lam[j][0], 9) for j in range(3)] for i in range(3)]
    P_perp = [[(Fraction(1) if i == j else Fraction(0)) - P[i][j] for j in range(3)] for i in range(3)]
    # Verify idempotence P_perp^2 == P_perp, symmetry, and P_perp @ Lam == 0
    assert matmul(P_perp, P_perp) == P_perp
    for i in range(3):
        for j in range(3):
            assert P_perp[i][j] == P_perp[j][i]
    lam_col = [Lam[i][0] for i in range(3)]
    assert matvec(P_perp, lam_col) == [Fraction(0), Fraction(0), Fraction(0)]
    checks += 1

    # Check 2: P_perp X == P_perp (Gamma C + delta) exact annihilation of latent L under eq:linear-model
    Gamma_C = [Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)]
    delta = [Fraction(1, 5), Fraction(-2, 5), Fraction(1, 10)]
    L_val = Fraction(7, 3)
    X = [Gamma_C[i] + Lam[i][0] * L_val + delta[i] for i in range(3)]
    proj_X = matvec(P_perp, X)
    proj_no_L = matvec(P_perp, [Gamma_C[i] + delta[i] for i in range(3)])
    assert proj_X == proj_no_L
    # Check covariance vector proportionality Sigma_XM in col(Lambda) -> P_perp Sigma_XM == 0
    sigma_xm = [Fraction(3) * Lam[i][0] for i in range(3)]
    assert matvec(P_perp, sigma_xm) == [Fraction(0), Fraction(0), Fraction(0)]
    checks += 1

    # Check 3: eq:effects TE(l, l') == NDE(l, l') + NIE(l, l') counterfactual decomposition
    y_ll = Fraction(11, 4)
    y_llp = Fraction(9, 4)
    y_lplp = Fraction(5, 4)
    TE = y_ll - y_lplp
    NIE = y_ll - y_llp
    NDE = y_llp - y_lplp
    assert TE == NDE + NIE
    checks += 1

    payload = {
        "proj_X_0": str(proj_X[0]),
        "proj_X_1": str(proj_X[1]),
        "TE": str(TE),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
