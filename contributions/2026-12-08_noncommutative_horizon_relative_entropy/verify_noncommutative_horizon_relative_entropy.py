#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for arXiv:2612.07497 (Spherical Horizon Deformation)."""

from fractions import Fraction
import hashlib
import json


def P_l(theta_sq: Fraction, rho_sq: Fraction, l_val: int) -> Fraction:
    return 1 - theta_sq * l_val * (l_val + 1) / (2 * rho_sq)


def check_spherical_deformation() -> dict:
    checks = []

    # 1. Mode factor monotonicity & cutoff P_L(theta) > 0 <=> theta^2 < 2*rho^2 / (L*(L+1))
    rho_sq = Fraction(100)
    theta_sq = Fraction(5, 2)  # boundary is L(L+1) < 200/2.5 = 80 => L <= 8 (8*9=72 < 80, 9*10=90 > 80)
    cutoff_L = 8
    for l_val in range(0, cutoff_L + 1):
        pl = P_l(theta_sq, rho_sq, l_val)
        assert 0 < pl <= 1
        if l_val == 0:
            assert pl == 1
        else:
            assert pl < P_l(theta_sq, rho_sq, l_val - 1)
    assert P_l(theta_sq, rho_sq, cutoff_L + 1) <= 0
    checks.append(("positivity_cutoff_L8", str(P_l(theta_sq, rho_sq, cutoff_L)), str(P_l(theta_sq, rho_sq, cutoff_L + 1))))

    # 2. Exact Madore fuzzy-sphere compatibility: theta^2 = rho^2 / (n^2 - 1), L = n - 1, n >= 2
    for n in range(2, 16):
        L = n - 1
        pl = P_l(Fraction(1, n * n - 1), Fraction(1), L)
        expected = 1 - Fraction(n * (n - 1), 2 * (n * n - 1))
        # Also equals (n + 2) / (2*(n + 1))!
        exact_closed = Fraction(n + 2, 2 * (n + 1))
        assert pl == expected == exact_closed
        assert pl > Fraction(1, 2), "Madore fuzzy cutoff factor always > 1/2"
        checks.append((f"madore_n{n}", str(pl)))

    # 3. Exact mode-wise relative entropy suppression & area correction A_l^eff(theta) / pi
    # With A_0 / pi = 4 * r0^2 and A_l^eff / pi = P_l(theta) * 4 * r0^2 = 4*r0^2 - 2*theta^2*l*(l+1)
    r0_sq = Fraction(49)
    th_sq = Fraction(1, 4)
    modes_S0 = {0: Fraction(3, 2), 1: Fraction(5, 4), 2: Fraction(7, 8), 3: Fraction(1, 3)}
    s_undeformed = sum(modes_S0.values())
    s_deformed = sum(P_l(th_sq, r0_sq, l_val) * val for l_val, val in modes_S0.items())
    delta_exact = (th_sq / (2 * r0_sq)) * sum(l_val * (l_val + 1) * val for l_val, val in modes_S0.items())
    assert s_undeformed - s_deformed == delta_exact
    assert 0 < s_deformed < s_undeformed
    for l_val in range(0, 6):
        area_over_pi = P_l(th_sq, r0_sq, l_val) * (4 * r0_sq)
        area_direct = 4 * r0_sq - 2 * th_sq * l_val * (l_val + 1)
        assert area_over_pi == area_direct
        if l_val == 1:
            assert area_direct == 4 * (r0_sq - th_sq), "l=1 Casimir squared radius match failed"
    checks.append(("rel_entropy_area_shift", str(s_undeformed), str(s_deformed), str(delta_exact)))

    payload = json.dumps(checks, separators=(",", ":"), sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"checks": len(checks), "cert_sha256": cert_sha}


if __name__ == "__main__":
    res = check_spherical_deformation()
    print(f"CHECKS: {res['checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {res['cert_sha256']}")
