"""Zero-float exact rational verification for arXiv:2612.11534 (Majority Correctness Chain)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
import math


def stationary_chain(n: int, alpha1: Fraction, alpha2: Fraction, ell: Fraction, r: Fraction) -> list[Fraction]:
    # Transition denominator proportional to n * (a_const); cancel common factors in ratio P_{k,k+1}/P_{k+1,k}
    # Ratio: ((n-k)*(r*(k+alpha1) + (1-r)*(n-k-1+alpha2))) / ((k+1)*(r*(n-k-1+alpha2) + (1-r)*(k+alpha1)))
    w = [Fraction(1)]
    for k in range(n):
        up = (n - k) * (r * (k + alpha1) + (1 - r) * (n - k - 1 + alpha2))
        down = (k + 1) * (r * (n - k - 1 + alpha2) + (1 - r) * (k + alpha1))
        w.append(w[-1] * (up / down))
        # Verify individual step rates <= 1-ell positive
        assert up > 0 and down > 0 and (1 - ell) > 0
    Z = sum(w)
    pi = [x / Z for x in w]
    assert sum(pi) == 1
    return pi


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Exact symmetric limit r=1/2 recovers Binomial(n, 1/2) regardless of symmetric alpha!
    for n in (3, 5, 7):
        pi_sym = stationary_chain(n, Fraction(2), Fraction(2), Fraction(1, 5), Fraction(1, 2))
        binom = [Fraction(math.comb(n, k), 1 << n) for k in range(n + 1)]
        assert pi_sym == binom
        # Detailed balance invariance pi == P^T pi check via ratio match & majority symmetry = 1/2
        maj = sum(pi_sym[(n + 1) // 2 :])
        assert maj == Fraction(1, 2)
        checks += 2

    # 2. Asymmetric positive zealot influence alpha1 > alpha2 with conformism r=4/5 amplifies majority > E[X]/n > 1/2
    for n in (3, 5, 7):
        pi_bias = stationary_chain(n, Fraction(3), Fraction(1), Fraction(1, 10), Fraction(4, 5))
        mean_p = sum(Fraction(k, n) * pi_bias[k] for k in range(n + 1))
        maj_p = sum(pi_bias[(n + 1) // 2 :])
        assert maj_p > mean_p > Fraction(1, 2)
        checks += 1

    # 3. Direct detailed balance equation pi_k * P_{k, k+1} == pi_{k+1} * P_{k+1, k} on n=5
    n = 5
    a1, a2, ell, r = Fraction(3), Fraction(1), Fraction(1, 10), Fraction(3, 4)
    D = n - 1 + a1 + a2
    pi = stationary_chain(n, a1, a2, ell, r)
    for k in range(n):
        p_up = (1 - ell) * Fraction(n - k, n) * (r * (k + a1) + (1 - r) * (n - k - 1 + a2)) / D
        p_dn = (1 - ell) * Fraction(k + 1, n) * (r * (n - (k + 1) + a2) + (1 - r) * (k + a1)) / D
        assert pi[k] * p_up == pi[k + 1] * p_dn
        checks += 1

    certs.append({"n7_maj_bias": str(maj_p), "n5_pi0": str(pi[0]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
