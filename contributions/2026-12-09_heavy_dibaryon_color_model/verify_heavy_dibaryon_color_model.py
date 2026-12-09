#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10358 (HeavyDibaryonColorModel)."""

from fractions import Fraction
import hashlib
import json


def internal_kinetic_energy(masses: list, momenta: list) -> tuple:
    """Compute sum(p_i^2/(2 m_i)), T_c = (sum p_i)^2/(2 sum m_i), and H_kin - T_c >= 0."""
    assert len(masses) == len(momenta) and all(m > 0 for m in masses)
    t_sum = sum((p * p) / (2 * m) for m, p in zip(masses, momenta))
    m_tot = sum(masses)
    p_tot = sum(momenta)
    t_cm = (p_tot * p_tot) / (2 * m_tot)
    return t_sum, t_cm, t_sum - t_cm


def yukawa_cutoff_factor(m_chi: Fraction, lambda_chi: Fraction) -> Fraction:
    """Prefactor Lambda^2 / (Lambda^2 - m_chi^2) for Lambda > m_chi > 0."""
    assert lambda_chi > m_chi > 0
    return (lambda_chi * lambda_chi) / (lambda_chi * lambda_chi - m_chi * m_chi)


def check_kinetic_cm_subtraction() -> dict:
    # Check 1: Non-negativity of internal kinetic energy after subtracting CM energy T_c
    masses = [Fraction(1, 1), Fraction(1, 1), Fraction(2, 1)]
    momenta = [Fraction(2, 1), Fraction(-1, 1), Fraction(3, 1)]
    t_sum, t_cm, t_int = internal_kinetic_energy(masses, momenta)
    assert t_sum == Fraction(19, 4) and t_cm == Fraction(2, 1) and t_int == Fraction(11, 4) >= 0
    # Cauchy-Schwarz cross check: 2 * M_tot * (T_sum - T_cm) == sum_{i<j} (m_j p_i - m_i p_j)^2 / (m_i m_j) >= 0
    cs_diff = Fraction(0, 1)
    for i in range(len(masses)):
        for j in range(i + 1, len(masses)):
            num = masses[j] * momenta[i] - masses[i] * momenta[j]
            cs_diff += (num * num) / (masses[i] * masses[j])
    assert 2 * sum(masses) * t_int == cs_diff
    return {"t_int": str(t_int), "cs_diff": str(cs_diff)}


def check_color_casimir_singlet_sum() -> dict:
    # Check 2: Color Casimir sum_i<j lambda_i . lambda_j = -(N * 16/3)/2 for color singlet N quarks
    casimir_q = Fraction(16, 3)
    pair_sum_3 = -(3 * casimir_q) / 2
    pair_sum_6 = -(6 * casimir_q) / 2
    assert pair_sum_3 == Fraction(-8, 1) and pair_sum_6 == Fraction(-16, 1)
    assert pair_sum_6 == 2 * pair_sum_3
    return {"pair_sum_3": str(pair_sum_3), "pair_sum_6": str(pair_sum_6)}


def check_yukawa_cutoff_and_confinement() -> dict:
    # Check 3: Positive Yukawa cutoff amplification and quadratic confinement V_CON >= 0 for color-bar3 pair
    m_pi = Fraction(14, 100)
    lam = Fraction(1, 1)
    fac = yukawa_cutoff_factor(m_pi, lam)
    assert fac == Fraction(2500, 2451) > Fraction(1, 1)
    # Color factor lambda_i . lambda_j = -8/3 in symmetric singlet/anti-triplet check:
    a_c = Fraction(1, 2)
    r_sq = Fraction(9, 4)
    v0 = Fraction(1, 4)
    lam_dot = Fraction(-8, 3)
    v_con = -a_c * lam_dot * (r_sq + v0)
    # -(1/2) * (-8/3) * (5/2) = (4/3)*(5/2) = 10/3
    assert v_con == Fraction(10, 3) > Fraction(0, 1)
    return {"yukawa_factor": str(fac), "v_con": str(v_con)}


def main() -> None:
    c1 = check_kinetic_cm_subtraction()
    c2 = check_color_casimir_singlet_sum()
    c3 = check_yukawa_cutoff_and_confinement()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
