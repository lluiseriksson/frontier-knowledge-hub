"""Exact zero-float verifier for arXiv:2612.09265 (Hyperbolic Wormholes GR)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: beta_A(r) = r_0^2 / r throat condition, flare-out beta'(r_0) = -1 < 1, & positivity for r > r_0
    r0 = Fraction(3, 1)
    def beta_A(r: Fraction) -> Fraction:
        return (r0 ** 2) / r
    def beta_A_prime(r: Fraction) -> Fraction:
        return -(r0 ** 2) / (r ** 2)

    assert beta_A(r0) == r0
    assert beta_A_prime(r0) == Fraction(-1) < Fraction(1)
    for r in [Fraction(4), Fraction(5), Fraction(10)]:
        assert 1 - beta_A(r) / r > Fraction(0)
    checks += 1

    # Check 2: EFE_rho, EFE_Pr -> NEC_r_gen & NEC_r_throat exact algebraic verification
    # 8*pi*rho = (b' - 2)/r^2; 8*pi*P_r = (2*a'/r)*(1 - b/r) + (2*r - b)/r^3
    for r in [Fraction(3), Fraction(4), Fraction(7)]:
        b = beta_A(r)
        bp = beta_A_prime(r)
        ap = Fraction(1, 5)
        efe_rho_8pi = (bp - 2) / (r ** 2)
        efe_pr_8pi = (2 * ap / r) * (1 - b / r) + (2 * r - b) / (r ** 3)
        nec_sum = efe_rho_8pi + efe_pr_8pi
        nec_gen = (2 * ap / r) * (1 - b / r) - (b - bp * r) / (r ** 3)
        assert nec_sum == nec_gen
    # At throat r = r0 where b = r0:
    nec_throat_direct = (beta_A_prime(r0) - 2) / (r0 ** 2) + (2 * r0 - beta_A(r0)) / (r0 ** 3)
    nec_throat_formula = -(1 - beta_A_prime(r0)) / (r0 ** 2)
    assert nec_throat_direct == nec_throat_formula == Fraction(-2, 9) < Fraction(0)
    checks += 1

    # Check 3: Zero-tidal-force alpha' = 0 exterior bulk exotic energy density & deficit beta - beta'*r = 2*r0^2/r
    r_ext = Fraction(5)
    assert beta_A(r_ext) - beta_A_prime(r_ext) * r_ext == 2 * (r0 ** 2) / r_ext
    efe_rho_ext = (beta_A_prime(r_ext) - 2) / (r_ext ** 2)
    assert efe_rho_ext < Fraction(0)
    checks += 1

    payload = {
        "nec_throat": str(nec_throat_formula),
        "deficit_r5": str(beta_A(r_ext) - beta_A_prime(r_ext) * r_ext),
        "efe_rho_r5": str(efe_rho_ext),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
