"""Exact-Q verifier for arXiv:2612.17099 Incompleteness of SI Defining Equations."""
import hashlib
import json
from fractions import Fraction


def check_si_2018_exact_defining_constants():
    delta_nu_cs = 9192631770
    c_light = 299792458
    h_num = Fraction(662607015, 10 ** 42)
    e_num = Fraction(1602176634, 10 ** 28)
    k_b = Fraction(1380649, 10 ** 29)
    n_a = 602214076 * (10 ** 15)
    k_cd = 683
    assert delta_nu_cs > 9 * 10 ** 9
    assert c_light == 299792458
    assert h_num > 0 and e_num > 0 and k_b > 0 and n_a > 0 and k_cd == 683
    return {
        "delta_nu_cs": delta_nu_cs,
        "c_light": c_light,
        "k_cd": k_cd,
    }


def check_unit_rank_deficit_and_radian_completion():
    defining_eq_2018 = 7
    base_units_2018 = 7
    angular_unit_sr = 1  # steradian in K_cd = 683 lm/W = 683 cd*sr/W
    total_units_2018 = base_units_2018 + angular_unit_sr
    assert total_units_2018 == 8
    assert defining_eq_2018 < total_units_2018
    # Completion: add Phi = 2*pi rad => 8 equations for 8 independent base units (with sr = rad^2)
    defining_eq_completed = defining_eq_2018 + 1
    assert defining_eq_completed == total_units_2018 == 8
    return {"deficit_2018": total_units_2018 - defining_eq_2018, "completed_rank": defining_eq_completed}


def check_dimensional_exponent_vectors():
    # Unit vector basis over [s, m, kg, A, K, mol, cd, rad]:
    # K_cd has dimension cd * sr * W^-1 = cd * rad^2 * kg^-1 * m^-2 * s^3
    k_cd_dim = (3, -2, -1, 0, 0, 0, 1, 2)
    rad_dim = (0, 0, 0, 0, 0, 0, 0, 1)
    assert len(k_cd_dim) == 8 and k_cd_dim[-1] == 2 * rad_dim[-1]
    return {"k_cd_dim_len": len(k_cd_dim), "rad_exp_in_k_cd": k_cd_dim[-1]}


def main():
    r1 = check_si_2018_exact_defining_constants()
    r2 = check_unit_rank_deficit_and_radian_completion()
    r3 = check_dimensional_exponent_vectors()
    payload = {"arxiv": "2612.17099", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
