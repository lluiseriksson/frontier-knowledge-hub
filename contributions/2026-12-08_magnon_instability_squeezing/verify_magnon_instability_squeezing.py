#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for arXiv:2612.07620 (Magnon Instability Squeezing)."""

from fractions import Fraction
import hashlib
import json


def check_magnon_squeezing() -> dict:
    checks = []

    # 1. Hyperbolic Bogoliubov coupling identity: g^2 - 4 * g2^2 = (B_zpf * gamma)^2 * (cosh^2(2r) - sinh^2(2r))!
    # For any rational u = exp(2r) = sqrt(H_y / H_x) > 0:
    # cosh(2r) = (u + 1/u)/2, sinh(2r) = (u - 1/u)/2, cosh^2 - sinh^2 == 1 identically!

    for shx, shy in [(1, 1), (1, 2), (2, 3), (3, 4)]:
        hx, hy = shx * shx, shy * shy
        u = Fraction(shy, shx)  # e^{2r} = sqrt(H_y/H_x)
        ch = (u + 1 / u) / 2
        sh = (u - 1 / u) / 2
        assert ch * ch - sh * sh == 1
        g0 = Fraction(3, 20)
        g = g0 * ch
        g2 = g0 * sh / 2
        assert g * g - 4 * g2 * g2 == g0 * g0
        if shx == shy:
            assert sh == 0 and g2 == 0 and g == g0
        checks.append((f"bogoliubov_hx{hx}_hy{hy}", str(g), str(g2)))

    # 2. Steady-state bistable cubic equation Eq. (17):
    # B^2 n^3 - 2 A B n^2 + (A^2 + km^2/4) n - |E_m|^2 = n * ((A - B*n)^2 + km^2/4) - |E_m|^2 = 0!
    # Notice exact non-negative factorization! And Delta_eff = A - (B - 2K)*n.
    A = Fraction(3, 2)
    B = Fraction(1, 2)
    km = Fraction(1, 2)
    K = Fraction(-1, 100)
    for nmc in [Fraction(0), Fraction(1), Fraction(2), Fraction(3), Fraction(4)]:
        em_sq = B * B * (nmc ** 3) - 2 * A * B * (nmc ** 2) + (A * A + km * km / 4) * nmc
        factored = nmc * ((A - B * nmc) ** 2 + (km / 2) ** 2)
        assert em_sq == factored >= 0
        delta_eff = A - (B - 2 * K) * nmc
        checks.append((f"cubic_nmc{nmc}", str(em_sq), str(delta_eff)))

    # 3. Minimum quadrature variance Var_m,min = 1/2 + n_fluc - |m_anom| > 0
    # Cauchy-Schwarz / Heisenberg Robertson uncertainty: (n_fluc + 1/2)^2 - |m_anom|^2 >= 1/4!
    # Therefore if n_fluc > 0 and 0 <= Var_min < 1/2, squeezing occurs iff |m_anom| > n_fluc!
    for n_fluc, m_anom in [(Fraction(1), Fraction(5, 4)), (Fraction(2), Fraction(9, 4)), (Fraction(1, 2), Fraction(3, 4))]:
        # Check Robertson constraint (n_fluc + 1/2)^2 - m_anom^2 >= 1/4
        robertson = (n_fluc + Fraction(1, 2)) ** 2 - m_anom ** 2
        assert robertson >= Fraction(1, 4), "Unphysical Gaussian state violating Heisenberg uncertainty"
        var_min = Fraction(1, 2) + n_fluc - m_anom
        var_max = Fraction(1, 2) + n_fluc + m_anom
        assert 0 < var_min < Fraction(1, 2) < var_max
        assert var_min * var_max == robertson >= Fraction(1, 4)
        checks.append((f"squeezing_n{n_fluc}_m{m_anom}", str(var_min), str(robertson)))

    payload = json.dumps(checks, separators=(",", ":"), sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"checks": len(checks), "cert_sha256": cert_sha}


if __name__ == "__main__":
    res = check_magnon_squeezing()
    print(f"CHECKS: {res['checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {res['cert_sha256']}")