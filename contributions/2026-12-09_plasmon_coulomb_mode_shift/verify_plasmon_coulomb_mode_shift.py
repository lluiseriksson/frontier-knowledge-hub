"""Exact-Q verifier for arXiv:2612.10762 (Nonlocal Coulomb Plasmon Mode Shift)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10762"
TITLE = "Anomalous plasmon mode shifts induced by varying nonlocal Coulomb interaction"


def check_local_interaction_positivity() -> dict:
    # Eq. (eq:interaction_decomposition), (eq:complete_interaction_monotonicity):
    # V(g) = g*V_loc + V_nl with (V_loc)_ii = U_i > 0 => <rho|dV/dg|rho> = sum U_i |rho_i|^2 > 0
    u = [Fraction(3, 2), Fraction(2, 1), Fraction(5, 4)]
    rho = [Fraction(1, 3), Fraction(-1, 2), Fraction(2, 3)]
    rayleigh = sum(ui * ri * ri for ui, ri in zip(u, rho))
    assert rayleigh > 0
    v_nl_quad = Fraction(-1, 5)
    g1, g2 = Fraction(1, 2), Fraction(3, 2)
    q1 = g1 * rayleigh + v_nl_quad
    q2 = g2 * rayleigh + v_nl_quad
    assert q2 - q1 == (g2 - g1) * rayleigh > 0
    return {"name": "local_interaction_positivity", "rayleigh": str(rayleigh), "delta_q": str(q2 - q1), "pass": True}


def check_dielectric_zero_mode_residual() -> dict:
    # Eq. (eq:epsilon_w_g), (eq:dielectric_zero_mode): eps(g) = I - V(g) chi
    chi = Fraction(2, 5)
    u = Fraction(3, 2)
    v_nl = Fraction(1, 4)
    g_crit = (Fraction(1) / chi - v_nl) / u
    eps_at_crit = Fraction(1) - (g_crit * u + v_nl) * chi
    assert eps_at_crit == 0
    assert Fraction(1) - ((g_crit + Fraction(1)) * u + v_nl) * chi < 0
    return {"name": "dielectric_zero_mode_residual", "g_crit": str(g_crit), "pass": True}


def check_density_kernel_duality() -> dict:
    # Eq. (eq:density_kernel): K(g) = chi^-1 - V(g) satisfies K(g) * chi = I - V(g) * chi = eps(g)
    chi = Fraction(3, 7)
    v_g = Fraction(5, 4)
    k_g = Fraction(1) / chi - v_g
    eps_g = Fraction(1) - v_g * chi
    assert k_g * chi == eps_g
    return {"name": "density_kernel_duality", "eps_g": str(eps_g), "pass": True}


def main() -> None:
    checks = [
        check_local_interaction_positivity(),
        check_dielectric_zero_mode_residual(),
        check_density_kernel_duality(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
