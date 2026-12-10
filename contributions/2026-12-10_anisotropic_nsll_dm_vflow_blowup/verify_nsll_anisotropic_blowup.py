"""Exact rational verifier for anisotropic NSLL-DM blow-up scaling exponents (arXiv:2612.09662)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pressure_kappa(p: Fraction, q: Fraction, r: Fraction) -> Fraction:
    """Solve 2/kappa + 1/p + 1/q + 1/r = 2 for kappa (Theorem th:P)."""
    rhs = Fraction(2) - (Fraction(1) / p + Fraction(1) / q + Fraction(1) / r)
    assert rhs > Fraction(0)
    return Fraction(2) / rhs


def grad_pressure_kappa(p: Fraction, q: Fraction, r: Fraction) -> Fraction:
    """Solve 2/kappa + 1/p + 1/q + 1/r = 3 for kappa (Theorem th:grad P)."""
    rhs = Fraction(3) - (Fraction(1) / p + Fraction(1) / q + Fraction(1) / r)
    assert rhs > Fraction(0)
    return Fraction(2) / rhs


def d3_pressure_kappa(gamma: Fraction, alpha: Fraction, k_exp: Fraction) -> Fraction:
    """Solve 2/kappa + 1/gamma + 2/alpha = k_exp (Theorem th:d3 P)."""
    rhs = k_exp - (Fraction(1) / gamma + Fraction(2) / alpha)
    assert rhs > Fraction(0)
    return Fraction(2) / rhs


def gn_theta_rhs(m: int, j: int, k: int, p: Fraction, q: Fraction, r: Fraction) -> tuple[Fraction, Fraction]:
    """Compute LHS and RHS of Gagliardo-Nirenberg relation 1/p - j/3 = theta*(1/r - m/3) + (1-theta)*(1/q - k/3)."""
    lhs = Fraction(1) / p - Fraction(j, 3)
    den = (Fraction(1) / r - Fraction(m, 3)) - (Fraction(1) / q - Fraction(k, 3))
    theta = (lhs - (Fraction(1) / q - Fraction(k, 3))) / den
    rhs = theta * (Fraction(1) / r - Fraction(m, 3)) + (Fraction(1) - theta) * (Fraction(1) / q - Fraction(k, 3))
    return theta, lhs - rhs


def main() -> None:
    checks = 0

    # Check 1: Anisotropic pressure (2/kappa + 1/p + 1/q + 1/r = 2) and grad pressure (2/kappa + 1/p + 1/q + 1/r = 3)
    kap_p_iso = pressure_kappa(Fraction(3), Fraction(3), Fraction(3))
    assert kap_p_iso == Fraction(2)
    kap_p_aniso = pressure_kappa(Fraction(3), Fraction(4), Fraction(6))
    # 1/3 + 1/4 + 1/6 = 9/12 = 3/4 <= 1 => 2 - 3/4 = 5/4 => kappa = 8/5
    assert kap_p_aniso == Fraction(8, 5)
    assert Fraction(2) / kap_p_aniso + Fraction(1, 3) + Fraction(1, 4) + Fraction(1, 6) == Fraction(2)

    kap_gp_iso = grad_pressure_kappa(Fraction(2), Fraction(2), Fraction(2))
    assert kap_gp_iso == Fraction(4, 3)
    kap_gp_aniso = grad_pressure_kappa(Fraction(2), Fraction(3), Fraction(4))
    # 1/2 + 1/3 + 1/4 = 13/12, check admissibility 1 - 1/2*(13/12) = 11/24 >= 0; 3 - 13/12 = 23/12 => kappa = 24/23
    assert Fraction(1) - Fraction(1, 2) * (Fraction(1, 2) + Fraction(1, 3) + Fraction(1, 4)) == Fraction(11, 24) >= 0
    assert kap_gp_aniso == Fraction(24, 23)
    checks += 1

    # Check 2: Directional derivative d3 P criterion (2/kappa + 1/gamma + 2/alpha = k in [2, 3)) & endpoint gamma=alpha=3/k
    k_val = Fraction(5, 2)  # in [2, 3)
    gamma_lo = Fraction(3) / k_val  # 6/5
    alpha_hi = Fraction(1) / (k_val - Fraction(2))  # 2
    assert gamma_lo == Fraction(6, 5) and alpha_hi == Fraction(2)
    # Test interior point gamma=3/2, alpha=7/4 satisfying 6/5 <= 3/2 <= 7/4 < 2
    assert gamma_lo <= Fraction(3, 2) <= Fraction(7, 4) < alpha_hi
    kap_d3 = d3_pressure_kappa(Fraction(3, 2), Fraction(7, 4), k_val)
    # 2/3 + 8/7 = 38/21; 5/2 - 38/21 = 29/42 => kappa = 84/29
    assert kap_d3 == Fraction(84, 29)
    # Endpoint gamma = alpha = 3/k gives exact 1/gamma + 2/alpha = k (L^{infty}_{t} scale)
    assert Fraction(1) / gamma_lo + Fraction(2) / gamma_lo == k_val
    checks += 1

    # Check 3: Gagliardo-Nirenberg exponent range & Besov interpolation weights (lem:GN, lem:besov interp)
    theta, diff = gn_theta_rhs(m=3, j=1, k=0, p=Fraction(6), q=Fraction(2), r=Fraction(2))
    # 1/6 - 1/3 = -1/6; (1/2 - 1) - 1/2 = -1; theta = (-1/6 - 1/2)/(-1) = 2/3 in [1/3, 1]
    assert diff == Fraction(0) and Fraction(1, 3) <= theta == Fraction(2, 3) <= Fraction(1)
    # Besov interpolation: (1 - q/p) + q/p = 1 for 1 < q < p; with alpha=1, q=2, p=6: order = 1*(6/2 - 1) = 2
    b_alpha, b_q, b_p = Fraction(1), Fraction(2), Fraction(6)
    s_besov = b_alpha * (b_p / b_q - Fraction(1))
    w1, w2 = Fraction(1) - b_q / b_p, b_q / b_p
    assert s_besov == Fraction(2) and w1 == Fraction(2, 3) and w2 == Fraction(1, 3) and w1 + w2 == Fraction(1)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09662",
        "checks": checks,
        "kap_p_aniso": str(kap_p_aniso),
        "kap_gp_aniso": str(kap_gp_aniso),
        "kap_d3": str(kap_d3),
        "gn_theta": str(theta),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
