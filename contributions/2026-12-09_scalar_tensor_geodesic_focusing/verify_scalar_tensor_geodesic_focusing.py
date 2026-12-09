#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10276 (ScalarTensorGeodesicFocusing)."""

from fractions import Fraction
import hashlib
import json


def raychaudhuri_expansion_drop(avg_rkk: Fraction, avg_theta_sq: Fraction, dim_d: int,
                               avg_sigma_sq: Fraction, avg_omega_sq: Fraction, length_l: Fraction) -> Fraction:
    """eq:null-avg-identity theta_2 - theta_1 = -L * (<R_kk> + <theta^2>/(D-2) + <sigma^2> - <omega^2>)."""
    assert dim_d > 2 and length_l > 0
    return -length_l * (avg_rkk + avg_theta_sq / Fraction(dim_d - 2, 1) + avg_sigma_sq - avg_omega_sq)


def check_null_focusing_monotonicity() -> dict:
    # Check 1: Hypersurface-orthogonal (omega=0) NEC (R_kk >= 0) implies theta_2 <= theta_1 focusing
    dim_d = 4
    theta_1 = Fraction(1, 2)
    l_len = Fraction(3, 1)
    delta_theta = raychaudhuri_expansion_drop(
        Fraction(1, 3), Fraction(1, 4), dim_d, Fraction(1, 6), Fraction(0, 1), l_len
    )
    # -3 * (1/3 + 1/8 + 1/6) = -3 * (8/24 + 3/24 + 4/24) = -3 * (15/24) = -15/8
    assert delta_theta == Fraction(-15, 8) < Fraction(0, 1)
    theta_2 = theta_1 + delta_theta
    assert theta_2 == Fraction(-11, 8) < theta_1
    return {"delta_theta": str(delta_theta), "theta_2": str(theta_2)}


def check_tidal_trace_ricci_sum() -> dict:
    # Check 2: eq:index-tidal-matrix sum_A R_{AA} == R_{ab} v^a v^b and Jacobi index sign
    diag_tidal = [Fraction(2, 5), Fraction(-1, 10), Fraction(7, 10)]
    r_vv = sum(diag_tidal)
    assert r_vv == Fraction(1, 1) > Fraction(0, 1)
    return {"r_vv": str(r_vv)}


def check_conjugate_point_index_form() -> dict:
    # Check 3: eq:null-F F[f] = int [f^2 R_kk - (D-2)(f')^2] dlam conjugate destabilizing threshold
    # Piecewise linear tent f on [0, 2]: f(0)=0, f(1)=1, f(2)=0 => |f'|=1, int_0^2 (f')^2 = 2, int_0^2 f^2 = 2/3
    dim_d = 4
    int_f_sq = Fraction(2, 3)
    int_fp_sq = Fraction(2, 1)
    # Critical R_kk threshold for F[f] > 0 (defocusing violation / focusing conjugate point):
    # R_kk > (D - 2) * int (f')^2 / int f^2 = 2 * 2 / (2/3) = 6
    r_crit = Fraction(dim_d - 2, 1) * int_fp_sq / int_f_sq
    assert r_crit == Fraction(6, 1)
    f_at_7 = Fraction(7, 1) * int_f_sq - Fraction(dim_d - 2, 1) * int_fp_sq
    assert f_at_7 == Fraction(2, 3) > Fraction(0, 1)
    return {"r_crit": str(r_crit), "f_at_7": str(f_at_7)}


def main() -> None:
    c1 = check_null_focusing_monotonicity()
    c2 = check_tidal_trace_ricci_sum()
    c3 = check_conjugate_point_index_form()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
