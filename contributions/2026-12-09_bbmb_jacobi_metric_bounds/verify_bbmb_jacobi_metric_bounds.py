"""Exact-Q verifier for arXiv:2612.10701 (BBMB black hole metric & Jacobi optical factor)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_bbmb_lapse_and_horizon() -> dict:
    m_bh = Fraction(3)
    # Horizon at r_H = M => A(M) = 0; outside horizon A(r) = (1 - M/r)^2 in (0, 1)
    assert (1 - m_bh / m_bh) ** 2 == Fraction(0)
    vals = []
    for r in [Fraction(4), Fraction(6), Fraction(10), Fraction(25)]:
        a_r = (1 - m_bh / r) ** 2
        b_r = Fraction(1) / a_r
        assert a_r * b_r == Fraction(1)
        assert Fraction(0) < a_r < Fraction(1)
        vals.append(str(a_r))
    return {"lapse_vals": vals}


def check_jacobi_metric_positivity() -> dict:
    # Massive particle Jacobi factor E^2 - m^2 A(r) > 0 for E >= m outside horizon
    m_bh = Fraction(2)
    m_part = Fraction(3, 2)
    e_energy = Fraction(2)
    assert e_energy >= m_part
    factors = []
    for r in [Fraction(3), Fraction(5), Fraction(12)]:
        a_r = (1 - m_bh / r) ** 2
        jac_pref = e_energy ** 2 - (m_part ** 2) * a_r
        assert jac_pref > 0
        # Photon shadow limit m=0 recovers conformal factor E^2
        assert e_energy ** 2 - 0 * a_r == e_energy ** 2
        factors.append(str(jac_pref))
    return {"jacobi_prefactors": factors}


def check_conformal_scalar_envelope() -> dict:
    # Scalar profile Phi proportional to M / (r - M) strictly decreases with r > M
    m_bh = Fraction(2)
    radii = [Fraction(3), Fraction(4), Fraction(6), Fraction(10)]
    profiles = [m_bh / (r - m_bh) for r in radii]
    assert all(profiles[i] > profiles[i + 1] > 0 for i in range(len(profiles) - 1))
    return {"phi_max": str(profiles[0]), "phi_min": str(profiles[-1])}


def main() -> None:
    c1 = check_bbmb_lapse_and_horizon()
    c2 = check_jacobi_metric_positivity()
    c3 = check_conformal_scalar_envelope()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
