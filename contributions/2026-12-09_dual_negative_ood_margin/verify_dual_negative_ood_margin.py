"""Exact-Q verifier for arXiv:2612.10632 (DNMPL dual-negative OOD energy ratio & pairwise margins)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_visual_negative_energy_decomposition() -> dict:
    # eq:supp:visual_decomposition: D+ = Z_pp + Z_pn, D- = Z_np + Z_nn,
    # E_+ = A_max / D+, r_v = D- / D+, E = E_+ / (1 + r_v) == A_max / (D+ + D-)
    a_max = Fraction(12)
    z_pp, z_pn = Fraction(10), Fraction(5)
    z_np, z_nn = Fraction(3), Fraction(2)
    d_plus = z_pp + z_pn
    d_minus = z_np + z_nn
    e_plus = a_max / d_plus
    r_v = d_minus / d_plus
    e_val = e_plus / (1 + r_v)
    assert e_val == a_max / (d_plus + d_minus)
    assert e_val <= e_plus
    return {"e_plus": str(e_plus), "r_v": str(r_v), "e_val": str(e_val)}


def check_pairwise_margin_ratio_factorization() -> dict:
    # eq:supp:pairwise_margin in ratio space:
    # E(x_I) / E(x_O) == (E_+(x_I) / E_+(x_O)) * ((1 + r_v(x_O)) / (1 + r_v(x_I)))
    e_p_I, r_v_I = Fraction(4, 5), Fraction(1, 5)
    e_p_O, r_v_O = Fraction(2, 5), Fraction(3, 5)
    e_I = e_p_I / (1 + r_v_I)
    e_O = e_p_O / (1 + r_v_O)
    assert e_I / e_O == (e_p_I / e_p_O) * ((1 + r_v_O) / (1 + r_v_I))
    assert e_I > e_O
    return {"energy_ratio": str(e_I / e_O)}


def check_batch_orthogonality_deviation() -> dict:
    # eq:supp:batch_deviation: delta_bar = 1 - (1/B) sum <z^+, z^-> in [0, 2]
    dots = [Fraction(1, 10), Fraction(-1, 5), Fraction(0), Fraction(1, 10)]
    delta_bar = 1 - Fraction(sum(dots), len(dots))
    assert Fraction(0) <= delta_bar <= Fraction(2)
    assert delta_bar == 1
    return {"delta_bar": str(delta_bar)}


def main() -> None:
    c1 = check_visual_negative_energy_decomposition()
    c2 = check_pairwise_margin_ratio_factorization()
    c3 = check_batch_orthogonality_deviation()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
