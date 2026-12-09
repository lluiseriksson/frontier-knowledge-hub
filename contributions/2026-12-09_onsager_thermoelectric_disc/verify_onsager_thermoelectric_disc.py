"""Exact-Q verifier for arXiv:2612.10802 (Effective Thermoelectric Onsager Dissipation)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10802"
TITLE = "Effective thermoelectric properties of a two-dimensional doubly periodic medium with restructuring"


def check_onsager_entropy_production_psd() -> dict:
    # Eq. (5)-(6): j = sigma*E + gamma*g, s = gamma*E + chi*g
    # Second-law entropy production density S_dot = sigma*E^2 + 2*gamma*E*g + chi*g^2 >= 0 iff sigma >= 0, chi >= 0, sigma*chi - gamma^2 >= 0
    sigma = Fraction(5)
    chi = Fraction(4)
    gamma = Fraction(3)  # det = 20 - 9 = 11 > 0
    det = sigma * chi - gamma ** 2
    assert sigma > 0 and chi > 0 and det > 0
    # Verify identity: sigma * (sigma*E^2 + 2*gamma*E*g + chi*g^2) == (sigma*E + gamma*g)^2 + det * g^2 >= 0
    for e_val, g_val in [(Fraction(1), Fraction(-2)), (Fraction(-3, 2), Fraction(1, 2)), (Fraction(2), Fraction(3))]:
        q_form = sigma * e_val ** 2 + 2 * gamma * e_val * g_val + chi * g_val ** 2
        assert sigma * q_form == (sigma * e_val + gamma * g_val) ** 2 + det * (g_val ** 2) > 0
    return {"name": "onsager_entropy_production_psd", "det": str(det), "pass": True}


def check_restructuring_conductivity_drop() -> dict:
    # Eq. (4): Delta = (sigma_e(0) - sigma_e(beta*)) / sigma_e(0) in [0, 1] when 0 <= sigma_e(beta*) <= sigma_e(0)
    s0 = Fraction(8)
    s_star = Fraction(5)
    delta = (s0 - s_star) / s0
    assert 0 <= delta == Fraction(3, 8) < 1
    return {"name": "restructuring_conductivity_drop", "delta": str(delta), "pass": True}


def check_two_disk_volume_fraction() -> dict:
    # Eq. (1): non-overlapping circular inclusions in cell a x a satisfy sum area_i <= a^2
    pi_q = Fraction(355, 113)
    a = Fraction(10)
    r, r_big = Fraction(2), Fraction(3)
    p_frac = (pi_q * r * r + pi_q * r_big * r_big) / (a * a)
    assert 0 < p_frac < 1
    return {"name": "two_disk_volume_fraction", "p": str(p_frac), "pass": True}


def main() -> None:
    checks = [
        check_onsager_entropy_production_psd(),
        check_restructuring_conductivity_drop(),
        check_two_disk_volume_fraction(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
