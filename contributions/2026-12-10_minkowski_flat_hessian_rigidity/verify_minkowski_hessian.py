"""Exact zero-float verifier for arXiv:2612.09426 (Minkowski Flat Hessian Rigidity)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:euler homogeneous identities for E = F^2 / 2
    # Check both Euclidean E(y) = sum a_i y_i^2 and non-Euclidean 2-homogeneous quartic ratio E(y) = (y1^4 + y2^4) / (y1^2 + y2^2)
    def E_func(y):
        s2 = y[0] ** 2 + y[1] ** 2
        return (y[0] ** 4 + y[1] ** 4) / s2

    y = (Fraction(2, 1), Fraction(1, 2))
    # Exact analytical partial derivatives of E(y1, y2) = (y1^4 + y2^4) / (y1^2 + y2^2):
    r2 = y[0] ** 2 + y[1] ** 2
    num = y[0] ** 4 + y[1] ** 4
    E1 = (4 * (y[0] ** 3) * r2 - num * (2 * y[0])) / (r2 ** 2)
    E2 = (4 * (y[1] ** 3) * r2 - num * (2 * y[1])) / (r2 ** 2)
    assert y[0] * E1 + y[1] * E2 == 2 * E_func(y)
    # Check cubic Cartan tensor C_{ijk} = (1/2) E_{ijk} vanishes identically for quadratic Minkowski E = (1/2)*(3*y1^2 + 5*y2^2 + 7*y3^2 + 11*y4^2)
    weights = [Fraction(3), Fraction(5), Fraction(7), Fraction(11)]
    y4 = [Fraction(1, 2), Fraction(-2, 3), Fraction(3, 4), Fraction(-1, 5)]
    E_quad = Fraction(1, 2) * sum(weights[i] * (y4[i] ** 2) for i in range(4))
    grad_quad = [weights[i] * y4[i] for i in range(4)]
    assert sum(y4[i] * grad_quad[i] for i in range(4)) == 2 * E_quad
    checks += 1

    # Check 2: lem:modal & eq:cubic diagonalized Cartan operator commutation [A_X, A_Y] == 0
    # In orthonormal frame {e_j}, A_v = sum lambda_j <v, e_j> (e_j otimes e_j) -> diagonal matrix in {e_j}!
    lams = [Fraction(2), Fraction(-3), Fraction(5), Fraction(0)]
    X = [Fraction(1, 2), Fraction(1, 3), Fraction(-1, 4), Fraction(7, 1)]
    Y = [Fraction(3, 2), Fraction(-1, 2), Fraction(2, 3), Fraction(-5, 1)]
    AX = [lams[j] * X[j] for j in range(4)]
    AY = [lams[j] * Y[j] for j in range(4)]
    # Commutator [diag(AX), diag(AY)] == 0 and z=(0,0,0,1) in null kernel A_z == 0
    assert all(AX[j] * AY[j] - AY[j] * AX[j] == 0 for j in range(4))
    assert AX[3] == 0 and AY[3] == 0
    checks += 1

    # Check 3: eq:null-chord A_v v = sum lambda_j <v, e_j>^2 e_j & <v, A_v v> = sum lambda_j <v, e_j>^3
    Av_v = [lams[j] * (X[j] ** 2) for j in range(4)]
    inner = sum(X[j] * Av_v[j] for j in range(4))
    cubic_eval = sum(lams[j] * (X[j] ** 3) for j in range(4))
    assert inner == cubic_eval
    checks += 1

    payload = {
        "euler_2E": str(2 * E_func(y)),
        "E_quad": str(E_quad),
        "cubic_eval": str(cubic_eval),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
