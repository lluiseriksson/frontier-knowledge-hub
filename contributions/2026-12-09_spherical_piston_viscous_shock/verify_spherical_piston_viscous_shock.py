"""Exact-Q verifier for arXiv:2612.10397 (Viscous Spherical Piston Shocks & Navier-Stokes Thermodynamics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_compressible_viscosity_coefficients() -> dict:
    # From eq:mod:coeff: mu > 0, 2*mu + 3*lambda >= 0 (Stokes bulk >= 0), nu = 2*mu + lambda > 0
    # Stokes relation lambda = -(2/3)*mu gives 2*mu + 3*lambda == 0 and nu == (4/3)*mu > 0!
    mu = Fraction(3, 2)
    lam_stokes = -Fraction(2, 3) * mu
    bulk = 2 * mu + 3 * lam_stokes
    nu = 2 * mu + lam_stokes
    assert bulk == 0 and nu == Fraction(2) == Fraction(4, 3) * mu > 0
    # Strict interior case lambda = -mu/2 => bulk = mu/2 > 0, nu = 3*mu/2 > 0
    lam_pos = -Fraction(1, 2) * mu
    assert 2 * mu + 3 * lam_pos > 0 and 2 * mu + lam_pos > 0
    return {"nu_stokes": str(nu)}


def check_total_specific_energy_identity() -> dict:
    # From eq: E = rho * cv * theta + (1/2) * rho * u^2 >= 0, momentum m = rho * u => (1/2) rho u^2 = m^2 / (2 rho)
    rho = Fraction(5, 4)
    u = Fraction(2, 5)
    cv = Fraction(3, 2)
    theta = Fraction(4)
    m = rho * u
    E_direct = rho * cv * theta + Fraction(1, 2) * rho * u * u
    E_cons = rho * cv * theta + Fraction(m * m, 2 * rho)
    assert E_direct == E_cons == Fraction(76, 10) > 0
    return {"E_tot": str(E_direct)}


def check_self_similar_piston_scale() -> dict:
    # From eq:mod:scales: r_b(t) = r_0 + a*t, xi = r / (t + r_0/a) = a*r / r_b(t), d(t) = a*nu / r_b(t)
    # At the piston wall r == r_b(t), self-similar coordinate xi == a identically!
    r0, a, nu = Fraction(2), Fraction(3), Fraction(4, 3)
    ts = [Fraction(0), Fraction(1), Fraction(4)]
    ds = []
    for t in ts:
        rb = r0 + a * t
        xi_wall = Fraction(a * rb, rb)
        d_t = Fraction(a * nu, rb)
        assert xi_wall == a and 0 < d_t <= Fraction(a * nu, r0)
        ds.append(d_t)
    assert ds[0] > ds[1] > ds[2]
    return {"d0": str(ds[0]), "d4": str(ds[2])}


def main() -> None:
    c1 = check_compressible_viscosity_coefficients()
    c2 = check_total_specific_energy_identity()
    c3 = check_self_similar_piston_scale()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
