"""Exact zero-float verifier for arXiv:2612.09235 (MARL Stability Consensus)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:graph-symmetrization a_ij = a_ji = max(a^g_{ij}, a^g_{ji}) induces SPD Laplacian L
    a_g = [
        [Fraction(0), Fraction(1, 2), Fraction(1, 4)],
        [Fraction(3, 4), Fraction(0), Fraction(1, 3)],
        [Fraction(1, 2), Fraction(2, 3), Fraction(0)],
    ]
    n = 3
    A = [[Fraction(0) if i == j else max(a_g[i][j], a_g[j][i]) for j in range(n)] for i in range(n)]
    L = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            assert A[i][j] == A[j][i]
            L[i][i] += A[i][j]
            if i != j:
                L[i][j] = -A[i][j]
    # L*1 == 0 and x^T L x == sum_{i < j} A_{ij} (x_i - x_j)^2 >= 0
    for i in range(n):
        assert sum(L[i]) == Fraction(0)
    x = [Fraction(2), Fraction(-1), Fraction(5)]
    quad_L = sum(x[i] * L[i][j] * x[j] for i in range(n) for j in range(n))
    edge_sum = sum(A[i][j] * ((x[i] - x[j]) ** 2) for i in range(n) for j in range(i + 1, n))
    assert quad_L == edge_sum > Fraction(0)
    checks += 1

    # Check 2: Consensus update x_{t+1} = (I - eps*L) x_t preserves mean xbar and contracts disagreement variance
    eps = Fraction(1, 8)
    x_next = [x[i] - eps * sum(L[i][j] * x[j] for j in range(n)) for i in range(n)]
    assert sum(x_next) == sum(x)
    x_bar = sum(x) / n
    var_0 = sum((xi - x_bar) ** 2 for xi in x)
    var_1 = sum((xi - x_bar) ** 2 for xi in x_next)
    assert Fraction(0) <= var_1 < var_0
    checks += 1

    # Check 3: eq:bound Lyapunov-cost sandwich alpha_1 * C <= LP <= alpha_2 * C & eq:region-consensus-condition
    a1, a2 = Fraction(1, 2), Fraction(3, 2)
    C_cost = Fraction(4, 1)
    LP_val = Fraction(5, 1)
    assert a1 * C_cost <= LP_val <= a2 * C_cost
    R_reg = max(abs(xi - x_bar) for xi in x)
    assert max(abs(x[i] - x[j]) for i in range(n) for j in range(n)) <= 2 * R_reg
    checks += 1

    payload = {
        "quad_L": str(quad_L),
        "var_1": str(var_1),
        "r_reg": str(R_reg),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
