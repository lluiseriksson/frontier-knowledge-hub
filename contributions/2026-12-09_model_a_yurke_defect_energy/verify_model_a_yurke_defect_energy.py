"""Exact-Q verifier for arXiv:2612.10808 (XY Model-A Free Energy & Yurke Defect Rate)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10808"
TITLE = "Learning Emergent Many-Body Defect Interactions through Equivariant Graph Neural Networks"


def check_xy_nematic_free_energy_nonneg() -> dict:
    # Eq. (eq:yurke_modelA): F = kappa * sum_{<ij>} (1 - cos(phi_i - phi_j)) >= 0
    # Using rational stereographic cosine cos(theta) = (1 - t^2) / (1 + t^2) in [-1, 1] identically!
    kappa = Fraction(3, 2)
    t_vals = [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3)]
    terms = []
    for t in t_vals:
        cos_th = (1 - t * t) / (1 + t * t)
        assert -1 <= cos_th <= 1
        e_edge = 1 - cos_th
        assert e_edge == (2 * t * t) / (1 + t * t) >= 0
        terms.append(e_edge)
    free_en = kappa * sum(terms)
    assert free_en > 0
    return {"name": "xy_nematic_free_energy_nonneg", "free_energy": str(free_en), "pass": True}


def check_yurke_coarsening_decay_sign() -> dict:
    # Eq. (eq:yurke): d rho / dt = -K_Y * rho^2 / ln(rho_c / rho) < 0 whenever K_Y > 0 and 0 < rho < rho_c
    k_y = Fraction(2)
    rho_c = Fraction(1)
    # Rational log proxy ln(r) > 0 for r = rho_c / rho > 1 via log_bound = 2*(r - 1)/(r + 1) > 0
    rates = []
    for rho in [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]:
        ratio = rho_c / rho
        assert ratio > 1
        log_pos = 2 * (ratio - 1) / (ratio + 1)
        drho_dt = -k_y * (rho ** 2) / log_pos
        assert drho_dt < 0
        rates.append(str(drho_dt))
    return {"name": "yurke_coarsening_decay_sign", "rates": rates, "pass": True}


def check_polarization_alignment_attractor() -> dict:
    # Eq. (eq:polarization): cubic restoring term alpha*(1 - |p|^2)*p pulls |p| -> 1 when alpha > 0
    alpha = Fraction(5)
    for p_sq in [Fraction(1, 4), Fraction(1), Fraction(9, 4)]:
        rad_force = alpha * (1 - p_sq)
        if p_sq < 1:
            assert rad_force > 0
        elif p_sq == 1:
            assert rad_force == 0
        else:
            assert rad_force < 0
    return {"name": "polarization_alignment_attractor", "pass": True}


def main() -> None:
    checks = [
        check_xy_nematic_free_energy_nonneg(),
        check_yurke_coarsening_decay_sign(),
        check_polarization_alignment_attractor(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
