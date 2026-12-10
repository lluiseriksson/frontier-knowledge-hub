"""Exact zero-float verifier for arXiv:2612.09261 (Factored CMDP Minimax)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import itertools
import json


def main() -> None:
    checks = 0

    # Check 1: eq:transition-factorization P(s'|x) = prod_{j=1}^d P_j(s'_j | x[Z_j]) sums to 1 over {0,1}^3
    p_factors = [
        {0: Fraction(1, 3), 1: Fraction(2, 3)},
        {0: Fraction(3, 5), 1: Fraction(2, 5)},
        {0: Fraction(1, 4), 1: Fraction(3, 4)},
    ]
    for pf in p_factors:
        assert pf[0] + pf[1] == Fraction(1)
    total_mass = Fraction(0)
    for s0, s1, s2 in itertools.product((0, 1), repeat=3):
        total_mass += p_factors[0][s0] * p_factors[1][s1] * p_factors[2][s2]
    assert total_mass == Fraction(1)
    checks += 1

    # Check 2: eq:tightened-empirical-lp & eq:slater-reward-comparison strictly feasible LP guarantees true safety
    b_limit = Fraction(2, 1)
    B_r = Fraction(1, 10)
    B_c = Fraction(1, 5)
    gamma = Fraction(3, 4)
    zeta = Fraction(1, 2)  # Slater margin b - V_c^{slater} >= zeta
    # Any empirical policy with Vhat_c <= b - B_c and true error |V_c - Vhat_c| <= B_c satisfies V_c <= b
    for Vhat_c in [Fraction(3, 2), Fraction(9, 5)]:
        assert Vhat_c <= b_limit - B_c
        for err in [Fraction(-1, 5), Fraction(0), Fraction(1, 5)]:
            V_c_true = Vhat_c + err
            assert V_c_true <= b_limit
    slater_gap = 2 * B_r + (2 * B_c) / (zeta * (1 - gamma))
    assert slater_gap == Fraction(1, 5) + Fraction(16, 5) == Fraction(17, 5)
    checks += 1

    # Check 3: eq:explicit-row-targets monotonicity & discounted value geometric sum
    iota = Fraction(4, 1)
    inv_om_g = 1 / (1 - gamma)  # 4
    def n_tau(tau: Fraction) -> Fraction:
        return iota * (inv_om_g + (inv_om_g ** 2) / tau + (inv_om_g ** 3) / (tau ** 2))
    assert n_tau(Fraction(1, 2)) > n_tau(Fraction(1, 1)) > n_tau(Fraction(2, 1))
    # Discounted return upper bound sum_{t=0}^T gamma^t < 1/(1-gamma)
    geom_sum = sum(gamma ** t for t in range(8))
    assert geom_sum < inv_om_g
    checks += 1

    payload = {
        "total_mass": str(total_mass),
        "slater_gap": str(slater_gap),
        "n_tau_1": str(n_tau(Fraction(1, 1))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
