"""Exact zero-float verifier for arXiv:2612.09135 (Gyroradius Turbulent Screening)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def peaking_factor(D: Fraction, DT: Fraction, Vp: Fraction, R_over_LTi: Fraction, R: Fraction) -> Fraction:
    return -(DT / D) * R_over_LTi - (R * Vp) / D


def main() -> None:
    checks_passed = 0

    # Check 1: Impurity flux decomposition Gamma_Z/n_Z = D/L_nZ + D_T/L_Ti + V_p and zero-flux peaking factor PF (eq:flux_decomposition, eq:pf_definition)
    D = Fraction(3, 2)
    DT = Fraction(-3, 5)  # negative thermodiffusion yields outward thermal screening (positive PF contribution)
    Vp = Fraction(-1, 4)  # inward pinch
    R = Fraction(3)
    L_Ti = Fraction(1, 2)
    R_over_LTi = R / L_Ti
    pf = peaking_factor(D, DT, Vp, R_over_LTi, R)
    # At zero flux: R/L_nZ = PF => 1/L_nZ = PF / R
    inv_LnZ = pf / R
    flux_over_n = D * inv_LnZ + DT / L_Ti + Vp
    assert flux_over_n == Fraction(0)
    assert pf == Fraction(29, 10)  # (3/5)/(3/2) * 6 + 3*(1/4)/(3/2) = 2/5*6 + 1/2 = 12/5 + 1/2 = 29/10
    checks_passed += 1

    # Check 2: Gyroradius ratio rho_Z^2 / rho_i^2 = (m_Z / (Z^2 * m_i)) * (T_Z / T_i)
    # Deuterium m_i = 2, Z_i = 1 vs Boron-10 (Z=5), Carbon-12 (Z=6), Tungsten-184 (Z=40) at T_Z = T_i
    m_i = Fraction(2)
    impurities = [
        ("B5+", Fraction(10), Fraction(5)),
        ("C6+", Fraction(12), Fraction(6)),
        ("W40+", Fraction(184), Fraction(40)),
    ]
    ratios = []
    for _, m_z, z_val in impurities:
        rho_sq_ratio = (m_z / (z_val * z_val * m_i))
        assert rho_sq_ratio < Fraction(1)
        ratios.append(str(rho_sq_ratio))
    # Higher Z gives stronger gyroradius reduction relative to m_Z / m_i
    assert Fraction(ratios[2]) < Fraction(ratios[1]) < Fraction(ratios[0])
    checks_passed += 1

    # Check 3: Kinetic energy & temperature-gradient factor (eps/T_i - 3/2) and thermal drift split (eq:reduced_tracer_evolution)
    Ti = Fraction(2)
    # Average over discrete Maxwellian-balanced nodes eps_k with mean (3/2)*Ti gives zero mean weight!
    nodes = [Fraction(1), Fraction(3), Fraction(5)]
    weights = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    mean_eps = sum(e * w for e, w in zip(nodes, weights))
    assert mean_eps == Fraction(3, 2) * Ti
    mean_grad_factor = sum((e / Ti - Fraction(3, 2)) * w for e, w in zip(nodes, weights))
    assert mean_grad_factor == Fraction(0)
    # Also check positive vs negative contributions across subthermal and superthermal nodes
    assert (nodes[0] / Ti - Fraction(3, 2)) < 0 and (nodes[2] / Ti - Fraction(3, 2)) > 0
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09135",
        "checks": checks_passed,
        "pf": str(pf),
        "rho_sq_ratios": ratios,
        "mean_eps": str(mean_eps),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
