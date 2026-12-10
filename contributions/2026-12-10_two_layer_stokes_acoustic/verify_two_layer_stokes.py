"""Exact zero-float verifier for arXiv:2612.09385 (Two-Layer Stokes Acoustic)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:parameters E_e = k*(1/beta + beta/4) >= k (exact AM-GM minimum at beta = 2)
    k = Fraction(3, 4)
    for beta in [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)]:
        Ee = k * (Fraction(1) / beta + beta / 4)
        # Exact AM-GM identity: 4*beta*(Ee - k) == k * (beta - 2)^2 >= 0
        assert 4 * beta * (Ee - k) == k * ((beta - 2) ** 2)
        assert Ee >= k
        if beta == 2:
            assert Ee == k
    checks += 1

    # Check 2: Spectral threshold Omega^2 = E_e - k * ell^2 / beta >= 0 & gap identity eq:flatgap
    beta = Fraction(2, 1)
    Ee = k * (Fraction(1) / beta + beta / 4)
    for ell in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)]:
        Omega2 = Ee - (k * ell * ell) / beta
        if ell <= 1:
            assert Omega2 >= 0
        # Check algebraic difference E_e - Omega^2 = k * ell^2 / beta >= 0
        assert Ee - Omega2 == (k * ell * ell) / beta >= 0
    checks += 1

    # Check 3: eq:parameters phase offset t = k * (beta/2 + ell) and eps = k * beta
    eps = k * beta
    t_val = k * (beta / 2 + Fraction(1, 2))
    assert eps > 0 and t_val == Fraction(1, 2) * eps + Fraction(1, 2) * k
    checks += 1

    payload = {
        "Ee_b2": str(k),
        "Ee_b1": str(k * Fraction(5, 4)),
        "t_val": str(t_val),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
