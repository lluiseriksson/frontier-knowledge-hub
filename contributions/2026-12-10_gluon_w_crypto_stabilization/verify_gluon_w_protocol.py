"""Exact zero-float verifier for arXiv:2612.09428 (Gluon W Stabilization)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: theorem:NoInsolvency & balance-sheet conservation
    # q(R, S_n) = min(q*, S_n * P_nt / R), L = q * R, E = R - L = (1 - q) * R >= 0
    q_star = Fraction(1, 3)
    P_nt = Fraction(1, 1)
    for R, S_n, S_p in [
        (Fraction(100), Fraction(20), Fraction(50)),   # healthy: r = 5 > 3 = 1/q*
        (Fraction(45), Fraction(20), Fraction(50)),    # post-crash but above 1/q* (r = 9/4? no 45/20 = 2.25 < 3 -> stressed)
        (Fraction(60), Fraction(20), Fraction(50)),    # exact boundary r = 3 = 1/q*
    ]:
        q = min(q_star, (S_n * P_nt) / R)
        L = q * R
        E = R - L
        P_n = (q * R) / S_n
        P_p = ((1 - q) * R) / S_p
        assert E >= 0 and L + E == R
        assert S_n * P_n + S_p * P_p == R
        if R > S_n * P_nt / q_star:
            assert q == (S_n * P_nt) / R and P_n == P_nt
    checks += 1

    # Check 2: Dynamic beta+ / beta- fees clamped in [phi_0, 1]
    phi0 = Fraction(1, 200)
    phi1 = Fraction(1, 10)
    for delta in [Fraction(-20), Fraction(0), Fraction(15), Fraction(2000)]:
        R = Fraction(100)
        phi_pos = min(Fraction(1), phi0 + phi1 * max(delta, Fraction(0)) / R)
        phi_neg = min(Fraction(1), phi0 + phi1 * max(-delta, Fraction(0)) / R)
        assert phi0 <= phi_pos <= Fraction(1)
        assert phi0 <= phi_neg <= Fraction(1)
        # Complementarity: at least one max{+-Delta, 0} == 0 so at most one surcharge triggers
        assert max(delta, Fraction(0)) * max(-delta, Fraction(0)) == 0
    checks += 1

    # Check 3: Reserve ratio r(R, S_n) = R / L = 1 / q(R, S_n) >= 1 / q* > 1
    for R in [Fraction(30), Fraction(60), Fraction(120)]:
        S_n = Fraction(20)
        q = min(q_star, (S_n * P_nt) / R)
        r = Fraction(1, 1) / q
        assert r >= Fraction(1, 1) / q_star and r * q == 1
    checks += 1

    payload = {
        "healthy_E": str((1 - min(q_star, Fraction(20, 100))) * 100),
        "stressed_Pn": str(min(q_star, Fraction(20, 45)) * 45 / 20),
        "r_healthy": str(Fraction(1) / min(q_star, Fraction(20, 100))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
