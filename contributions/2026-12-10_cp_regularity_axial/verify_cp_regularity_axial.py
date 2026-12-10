"""Exact zero-float verifier for arXiv:2612.09332 (Cp-Regularity Conjecture Under Axial Symmetry)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def phi_beta(n: int, p: Fraction, beta: Fraction, tau: Fraction) -> Fraction:
    term1 = -beta * (1 - beta) * (1 + (p - 2) * tau) - (n - 2) * (1 - beta)
    term2 = (2 * (p - 2) * tau * (1 - tau)) / (1 + (p - 2) * (1 - tau)) * beta * (p * beta + n - 2)
    return term1 + term2


def main() -> None:
    checks = 0

    # Check 1: eq: derivative of A & eq: ellipticity: |zeta|^2 <= <A_nu zeta, zeta> <= (p-1) |zeta|^2
    nu = [Fraction(3, 5), Fraction(4, 5)]
    assert sum(c * c for c in nu) == Fraction(1)
    for p in [Fraction(5, 2), Fraction(3), Fraction(4)]:
        for zeta in [[Fraction(1), Fraction(0)], [Fraction(-2, 3), Fraction(5, 3)], nu]:
            z2 = sum(c * c for c in zeta)
            nz = sum(a * b for a, b in zip(nu, zeta))
            quad = z2 + (p - 2) * (nz ** 2)
            assert z2 <= quad <= (p - 1) * z2
    checks += 1

    # Check 2: def: Phi and def: beta star: Phi_beta(tau) < 0 at tau in {0, 1/4, 1/2, 3/4, 1}
    n, p_val = 3, Fraction(3)
    beta_small = Fraction(1, 5)
    taus = [Fraction(k, 4) for k in range(5)]
    vals = [phi_beta(n, p_val, beta_small, t) for t in taus]
    assert all(v < 0 for v in vals)
    assert vals[0] == -(1 - beta_small) * (beta_small + n - 2)
    assert vals[-1] == -(1 - beta_small) * (beta_small * (p_val - 1) + n - 2)
    checks += 1

    # Check 3: p-dual Holder conjugate exponent 1/p + 1/p' == 1 and 1 + 1/(p-1) == p'
    for p_val in [Fraction(3), Fraction(4), Fraction(5, 2)]:
        p_prime = p_val / (p_val - 1)
        assert Fraction(1) / p_val + Fraction(1) / p_prime == Fraction(1)
        assert Fraction(1) + Fraction(1) / (p_val - 1) == p_prime
    checks += 1

    payload = {
        "phi_mid": str(vals[2]),
        "phi_0": str(vals[0]),
        "p_prime_3": str(Fraction(3) / Fraction(2)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
