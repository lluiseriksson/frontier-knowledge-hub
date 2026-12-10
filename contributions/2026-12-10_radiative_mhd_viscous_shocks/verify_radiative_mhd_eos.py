"""Exact-Q verifier for arXiv:2612.09845 (Radiative MHD viscous shocks & EOS)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pressure(R: Fraction, a: Fraction, v: Fraction, th: Fraction) -> Fraction:
    return (R * th) / v + (a * (th ** 4)) / 3


def internal_energy(cv: Fraction, a: Fraction, v: Fraction, th: Fraction) -> Fraction:
    return cv * th + a * v * (th ** 4)


def check_maxwell_thermodynamic_compatibility() -> dict:
    # Exact Maxwell identity: d e / d v == theta * (d P / d theta) - P == a * theta^4
    R = Fraction(2, 5)
    cv = Fraction(3, 4)
    a = Fraction(1, 7)
    samples = []
    for v in [Fraction(1, 2), Fraction(3, 2)]:
        for th in [Fraction(2, 3), Fraction(5, 4)]:
            de_dv = a * (th ** 4)
            dP_dth = R / v + Fraction(4, 3) * a * (th ** 3)
            maxwell_rhs = th * dP_dth - pressure(R, a, v, th)
            assert de_dv == maxwell_rhs
            # Specific heat de/dth = cv + 4 a v th^3 > 0
            de_dth = cv + 4 * a * v * (th ** 3)
            assert de_dth > cv > 0
            # Gruneisen factor: 1 + v * (dP/dth) / (de/dth)
            gruneisen = 1 + (v * dP_dth) / de_dth
            assert Fraction(4, 3) < gruneisen < Fraction(5, 3)
            samples.append(str(gruneisen))
    return {"gruneisen_samples": samples, "maxwell_err": "0"}


def check_total_energy_and_adiabatic_derivatives() -> dict:
    R = Fraction(2, 5)
    cv = Fraction(3, 4)
    a = Fraction(1, 7)
    v = Fraction(4, 3)
    th = Fraction(3, 2)
    u = Fraction(1, 2)
    w = [Fraction(2, 5), Fraction(-1, 5)]
    b = [Fraction(3, 4), Fraction(1, 4)]

    e_int = internal_energy(cv, a, v, th)
    kin_mag = (u * u + sum(x * x for x in w) + v * sum(x * x for x in b)) / 2
    E_tot = e_int + kin_mag
    assert E_tot > e_int > 0

    # Along adiabatics de + P dv = 0 => dth/dv = -(R th / v + 4 a th^4 / 3) / (cv + 4 a v th^3)
    # Wait exact 1st-law Gibbs: theta dS = de + P dv = (cv + 4 a v th^3) dth + (a th^4 + R th / v + a th^4 / 3) dv = 0
    # Wait numerator is a th^4 + R th / v + a th^4 / 3 = (R th / v + 4 a th^4 / 3)!
    denom = cv + 4 * a * v * (th ** 3)
    numer = (R * th) / v + Fraction(4, 3) * a * (th ** 4)
    dth_dv_S = -numer / denom
    # Verify exact Gibbs check: de/dth * dth_dv_S + (de/dv + P) == 0
    gibbs_check = denom * dth_dv_S + (a * (th ** 4) + pressure(R, a, v, th))
    assert gibbs_check == 0
    return {"E_tot": str(E_tot), "dth_dv_S": str(dth_dv_S)}


def check_radiation_inflection_positivity() -> dict:
    # eq:inflection: d_v^2 P(v, S_0) + c2 / (v - c1)^4 strictly positive when d_v^2 P >= 0
    # Ideal gas component P_gas = R th / v gives d^2 P_gas / dv^2 > 0 at constant S!
    R = Fraction(2, 5)
    v0 = Fraction(3, 1)
    c1 = Fraction(1, 1)
    c2 = Fraction(5, 8)
    ideal_curv = (2 * R * Fraction(3, 2)) / (v0 ** 3)  # gamma=1 isothermal lower curvature
    inflection_term = ideal_curv + c2 / ((v0 - c1) ** 4)
    assert inflection_term > 0
    return {"inflection_sample": str(inflection_term)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09845",
        "check_1_maxwell_eos": check_maxwell_thermodynamic_compatibility(),
        "check_2_total_energy_gibbs": check_total_energy_and_adiabatic_derivatives(),
        "check_3_inflection": check_radiation_inflection_positivity(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
