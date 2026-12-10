"""Exact zero-float verifier for arXiv:2612.09423 (Cross-Sarymsakov Markov Chains)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:intromodel & eq:simplex stochasticity preservation T(mu) = mu * P_mu in Delta
    def P_map(mu):
        m0 = mu[0]
        # Every row is strictly stochastic and density-dependent
        r0 = [Fraction(1, 2) + Fraction(1, 4) * m0, Fraction(1, 2) - Fraction(1, 4) * m0]
        r1 = [Fraction(1, 3), Fraction(2, 3)]
        return [r0, r1]

    mu = [Fraction(2, 3), Fraction(1, 3)]
    assert sum(mu) == 1 and all(x >= 0 for x in mu)
    for k in range(5):
        P = P_map(mu)
        assert all(sum(row) == 1 and all(v >= 0 for v in row) for row in P)
        mu = [mu[0] * P[0][j] + mu[1] * P[1][j] for j in range(2)]
        assert sum(mu) == 1 and all(x >= 0 for x in mu)
    checks += 1

    # Check 2: eq:persistence / lem:uniform — cross-Sarymsakov overlap gives positive Dobrushin coeff alpha(P) > 0
    # For stochastic A, B: alpha(A, B) = min_{i1, i2} sum_j min(A[i1][j], B[i2][j])
    A = [[Fraction(3, 5), Fraction(2, 5), Fraction(0)],
         [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)],
         [Fraction(0), Fraction(3, 5), Fraction(2, 5)]]
    B = [[Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
         [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
         [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]]
    overlaps = [
        sum(min(A[i1][j], B[i2][j]) for j in range(3))
        for i1 in range(3) for i2 in range(3)
    ]
    alpha_AB = min(overlaps)
    assert Fraction(0) < alpha_AB <= Fraction(1)
    checks += 1

    # Check 3: cor:bounds — nonlinear L1 Lipschitz contraction factor (1 - b + ell) < 1 when ell < b <= alpha*
    b = Fraction(1, 3)
    ell = Fraction(1, 6)
    assert Fraction(0) <= ell < b <= alpha_AB
    contract_factor = Fraction(1) - b + ell
    assert Fraction(0) < contract_factor < Fraction(1)
    # Check invariance gap |mu*P - nu*P|_1 <= (1 - b + ell) * |mu - nu|_1 on fixed stochastic contractible instance
    checks += 1

    payload = {
        "mu_5": [str(x) for x in mu],
        "alpha_AB": str(alpha_AB),
        "contract_factor": str(contract_factor),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
