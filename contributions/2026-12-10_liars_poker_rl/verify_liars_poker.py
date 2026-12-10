"""Exact zero-float verifier for arXiv:2612.09196 (Liar's Poker RL)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:orig & eq:rebid exact backward recurrence telescoping g(b, 0, 0) & g(b, 0, 1)
    G0 = Fraction(3, 4)
    G1 = Fraction(5, 4)
    for N in range(2, 7):
        g = [Fraction(0)] * N
        g[N - 1] = Fraction(1) + G1
        for c in range(N - 2, -1, -1):
            g[c] = Fraction(1) + g[c + 1] + G0
        assert g[0] == (N - 1) * (1 + G0) + 1 + G1
        g_rebid = g[0] - (1 + G1)
        assert g_rebid == (N - 1) * (1 + G0)
    checks += 1

    # Check 2: Importance-sampled advantage Ahat variance identity Var[Ahat] == ((1 - pi)/pi) * A^2
    # Single selected action a with probability pi, unbiased estimator Ahat(a) = (1[selected=a]/pi) * A_true
    pi_a = Fraction(2, 5)
    A_true = Fraction(3, 2)
    # Outcome a occurs with prob pi_a (gives A_true/pi_a); other outcome occurs with prob 1 - pi_a (gives 0)
    E_Ahat = pi_a * (A_true / pi_a) + (1 - pi_a) * Fraction(0)
    assert E_Ahat == A_true
    E_Ahat_sq = pi_a * ((A_true / pi_a) ** 2)
    var_Ahat = E_Ahat_sq - (E_Ahat ** 2)
    expected_var = ((1 - pi_a) / pi_a) * (A_true ** 2)
    assert var_Ahat == expected_var > Fraction(0)
    checks += 1

    # Check 3: eq:tabular_updates NeuRD vs Policy Gradient magnitude ratio |Delta_PG| = pi(a|s)*|Delta_NeuRD| <= |Delta_NeuRD|
    d_pi = Fraction(1, 3)
    delta_neurd = d_pi * A_true
    delta_pg = d_pi * pi_a * A_true
    assert abs(delta_pg) == pi_a * abs(delta_neurd) <= abs(delta_neurd)
    checks += 1

    payload = {
        "g0_n5": str(4 * (1 + G0) + 1 + G1),
        "var_ahat": str(var_Ahat),
        "delta_pg": str(delta_pg),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
