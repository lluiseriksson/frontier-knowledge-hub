"""Exact zero-float verifier for arXiv:2612.09270 (Survival RCT LOO)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:main-ulr unweighted log-rank statistic U_LR vanishes identically under equal hazards
    # 6 subjects across 2 event times t=1,2: A_i in {0, 1}, equal event hazard rate p_t in each arm
    A = [1, 1, 1, 0, 0, 0]
    n = len(A)
    # At t=1: at-risk Y_1 = 3, Y_0 = 3; events dN = [1,0,0, 1,0,0] -> dNbar_1/Ybar_1 == dNbar_0/Ybar_0 == 1/3
    # At t=2: at-risk Y_1 = 2, Y_0 = 2; events dN = [0,1,0, 0,1,0] -> hazard == 1/2 in each arm
    Y_t = [[1, 1, 1, 1, 1, 1], [0, 1, 1, 0, 1, 1]]
    dN_t = [[1, 0, 0, 1, 0, 0], [0, 1, 0, 0, 1, 0]]
    U_LR = Fraction(0)
    sigma_sq = Fraction(0)
    for t in range(2):
        Y1 = sum(Y_t[t][i] for i in range(n) if A[i] == 1) / Fraction(n)
        Y0 = sum(Y_t[t][i] for i in range(n) if A[i] == 0) / Fraction(n)
        Ybar = Y1 + Y0
        zeta = Y1 / Ybar
        for i in range(n):
            U_LR += (A[i] - zeta) * dN_t[t][i] / Fraction(n)
        dNbar = sum(dN_t[t]) / Fraction(n)
        sigma_sq += (Y1 * Y0 / (Ybar * Ybar)) * dNbar
    assert U_LR == Fraction(0)
    checks += 1

    # Check 2: eq:main-vlr variance AM-GM upper bound Ybar_1 * Ybar_0 / Ybar^2 <= 1/4
    total_dNbar = sum(sum(dN_t[t]) for t in range(2)) / Fraction(n)
    assert Fraction(0) <= sigma_sq <= Fraction(1, 4) * total_dNbar
    # Unequal arm ratio test: Y1=2/6, Y0=4/6 -> Y1*Y0/Y^2 = 8/36 = 2/9 < 1/4
    assert (Fraction(2, 6) * Fraction(4, 6)) / (Fraction(1) ** 2) == Fraction(2, 9) < Fraction(1, 4)
    checks += 1

    # Check 3: Influence O_i^{(a)} equivalence A*(1-zeta)*dN1 - (1-A)*zeta*dN0 == (A - zeta)*dN for A in {0,1}
    for zeta in [Fraction(1, 3), Fraction(1, 2), Fraction(3, 5)]:
        for a_i in (0, 1):
            dN_val = Fraction(1, 1)
            lhs = (a_i - zeta) * dN_val
            rhs = a_i * (1 - zeta) * dN_val - (1 - a_i) * zeta * dN_val
            assert lhs == rhs
    checks += 1

    payload = {
        "u_lr": str(U_LR),
        "sigma_sq": str(sigma_sq),
        "total_dnbar": str(total_dNbar),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
