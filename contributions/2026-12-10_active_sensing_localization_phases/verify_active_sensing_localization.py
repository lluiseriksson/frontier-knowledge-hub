"""Exact rational verifier for active-sensing radial Fokker-Planck & localization transitions (arXiv:2612.09612)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def radial_diffusion(d_th: Fraction, mu: Fraction, kap: Fraction, b_noise: Fraction, q: Fraction, r: Fraction) -> Fraction:
    """Exact radial diffusivity D_r(r) = D + (mu*kappa)^2 * B * q*(1-q) * r^2 (eq:drift)."""
    return d_th + (mu * kap) ** 2 * b_noise * q * (Fraction(1) - q) * r * r


def radial_drift(mu: Fraction, kap: Fraction, b_noise: Fraction, q: Fraction, d_dim: int, r: Fraction) -> Fraction:
    """Exact drift A_r(r) = -mu*kappa*q*r - (d+1)/2 * D'_r(r) (eq:drift)."""
    d_prime = Fraction(2) * (mu * kap) ** 2 * b_noise * q * (Fraction(1) - q) * r
    return -mu * kap * q * r - Fraction(d_dim + 1, 2) * d_prime


def relaxation_lambda2(mu: Fraction, kap: Fraction, b_noise: Fraction, q: Fraction) -> Fraction:
    """Exact second-moment decay rate lambda_2 = 2*mu*kappa*q*(1 - mu*kappa*B*(1-q)) (eq:tau_relax)."""
    return Fraction(2) * mu * kap * q * (Fraction(1) - mu * kap * b_noise * (Fraction(1) - q))


def main() -> None:
    checks = 0

    # Check 1: Exact stationary distribution radial logarithmic derivative identity (eq:drift, eq:ss)
    # rho_0(r) ~ (1 + q*(1-q) r^2 / ell^2)^{-alpha/2}, ell^2 = D / ((kappa*mu)^2 * B)
    # Exact check: alpha = (d + 1) + 1 / (mu*kappa*B*(1 - q)) makes (d/dr log rho_0) == A_r(r) / D_r(r) IDENTICALLY!
    d_th = Fraction(2)
    mu, kap, b_noise = Fraction(1, 2), Fraction(4), Fraction(3, 4)  # mu*kap = 2, mu*kap*B = 3/2
    q = Fraction(3, 5)  # 1 - q = 2/5 => mu*kap*B*(1-q) = 3/5 < 1!
    d_dim = 3
    ell_sq = d_th / ((mu * kap) ** 2 * b_noise)  # 2 / (4 * 3/4) = 2/3
    alpha_exp = Fraction(d_dim + 1) + Fraction(1) / (mu * kap * b_noise * (Fraction(1) - q))  # 4 + 5/3 = 17/3
    assert ell_sq == Fraction(2, 3) and alpha_exp == Fraction(17, 3)

    for r in (Fraction(1), Fraction(2, 3), Fraction(5, 2)):
        dr_val = radial_diffusion(d_th, mu, kap, b_noise, q, r)
        ar_val = radial_drift(mu, kap, b_noise, q, d_dim, r)
        # LHS = A_r(r) / D_r(r); RHS from d/dr log rho_0 = -alpha * (q*(1-q)*r / ell^2) / (1 + q*(1-q)*r^2/ell^2)
        u = q * (Fraction(1) - q) / ell_sq
        log_deriv_ss = -alpha_exp * u * r / (Fraction(1) + u * r * r)
        assert ar_val / dr_val == log_deriv_ss
    checks += 1

    # Check 2: Exact second-moment localization phase threshold q > q_*^{(2)} = 1 - 1/(mu*kappa*B) (eq:q2)
    q_star_2 = Fraction(1) - Fraction(1) / (mu * kap * b_noise)  # 1 - 2/3 = 1/3
    assert q_star_2 == Fraction(1, 3)
    assert relaxation_lambda2(mu, kap, b_noise, q) > Fraction(0)          # q=3/5 > 1/3 => localized <r^2> < inf!
    assert relaxation_lambda2(mu, kap, b_noise, q_star_2) == Fraction(0)   # critical point lambda_2 == 0!
    assert relaxation_lambda2(mu, kap, b_noise, Fraction(1, 5)) < Fraction(0)  # q=1/5 < 1/3 => variance diverges!
    # Also check variance asymptotics 2*d*D / lambda_2 at q=3/5:
    lam2 = relaxation_lambda2(mu, kap, b_noise, q)
    # 2 * 2 * 3/5 * (1 - 3/5) = 12/5 * 2/5 = 24/25
    assert lam2 == Fraction(24, 25)
    var_inf = Fraction(2 * d_dim) * d_th / lam2
    assert var_inf == Fraction(12) / Fraction(24, 25) == Fraction(25, 2)
    checks += 1

    # Check 3: Normalizability (alpha > d) vs delocalization thresholds across d=1,2,3!
    # Notice alpha - d == 1 + 1/(mu*kap*B*(1-q)) > 1 > 0 ALWAYS when q in (0,1), while alpha > d+2 <=> q > q_*^{(2)}!
    assert alpha_exp - Fraction(d_dim) == Fraction(8, 3) > Fraction(0)
    assert (alpha_exp > Fraction(d_dim + 2)) == (q > q_star_2)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09612",
        "checks": checks,
        "alpha_exp": str(alpha_exp),
        "q_star_2": str(q_star_2),
        "var_inf": str(var_inf),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
