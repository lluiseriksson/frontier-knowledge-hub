"""Exact zero-float verifier for arXiv:2612.09251 (DESI String Gauss-Bonnet Gravity)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:RG flat FRW Ricci scalar R = 6*(2*H^2 + Hdot) & Gauss-Bonnet G = 24*H^2*(H^2 + Hdot)
    for H in [Fraction(1, 2), Fraction(1, 1), Fraction(3, 2)]:
        for Hdot in [Fraction(-1, 3), Fraction(0), Fraction(1, 4)]:
            R = 6 * (2 * H * H + Hdot)
            G_gb = 24 * (H * H) * (H * H + Hdot)
            # Exact decoupling identity 4*H^2 * R - G == 24 * H^4
            assert 4 * (H * H) * R - G_gb == 24 * (H ** 4)
            # Deceleration parameter q = -1 - Hdot / H^2
            q = -1 - Hdot / (H * H)
            assert R == 6 * (H * H) * (1 - q)
            assert G_gb == -24 * (H ** 4) * q
    # de Sitter limit Hdot == 0 -> G_gb == R^2 / 6
    H_ds = Fraction(2, 1)
    assert 24 * (H_ds ** 4) == ((12 * (H_ds ** 2)) ** 2) / 6
    checks += 1

    # Check 2: eq:cont & eq:rhoXr matter + radiation density evolution and equality epoch a_eq = X_r
    X_r = Fraction(29656, 100_000_000)  # 2.9656 * 10^-4
    rho_m0 = Fraction(1, 1)
    rho_r0 = X_r * rho_m0
    def rho_m(a: Fraction) -> Fraction:
        return rho_m0 / (a ** 3)
    def rho_r(a: Fraction) -> Fraction:
        return rho_r0 / (a ** 4)
    assert rho_m(X_r) == rho_r(X_r)  # exact matter-radiation equality at a = X_r!
    assert rho_m(Fraction(1)) > rho_r(Fraction(1))
    checks += 1

    # Check 3: eq:cont continuity scaling exponent check 3*(1 + w) for dust w=0 & radiation w=1/3
    assert 3 * (1 + Fraction(0)) == Fraction(3)
    assert 3 * (1 + Fraction(1, 3)) == Fraction(4)
    checks += 1

    payload = {
        "gb_ds_h2": str(24 * (H_ds ** 4)),
        "x_r": str(X_r),
        "r_val_sample": str(6 * (2 * Fraction(1) + Fraction(1, 4))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
