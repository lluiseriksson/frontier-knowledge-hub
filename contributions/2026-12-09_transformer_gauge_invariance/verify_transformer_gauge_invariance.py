"""Exact-Q verifier for arXiv:2612.10685 (Transformer weight gauges & identifiability bounds)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    rows, inner, cols = len(a), len(b), len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def check_ov_gauge_and_swiglu_scaling() -> dict:
    # W_V -> C V, W_O -> O C^{-1} preserves O * V identically
    c = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(3)]]
    c_inv = [[Fraction(1, 2), Fraction(-1, 6)], [Fraction(0), Fraction(1, 3)]]
    assert mat_mul(c, c_inv) == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    o_mat = [[Fraction(3), Fraction(-1)], [Fraction(2), Fraction(5)]]
    v_mat = [[Fraction(1), Fraction(4)], [Fraction(-2), Fraction(3)]]
    ov_orig = mat_mul(o_mat, v_mat)
    ov_gauge = mat_mul(mat_mul(o_mat, c_inv), mat_mul(c, v_mat))
    assert ov_orig == ov_gauge

    # SwiGLU hidden neuron gauge: u -> k*u, d -> (1/k)*d preserves d * u
    u, d, k = Fraction(5, 3), Fraction(7, 2), Fraction(4, 9)
    assert (k * u) * ((1 / k) * d) == u * d
    return {"ov_00": str(ov_orig[0][0])}


def check_rotary_commutator_gauge() -> dict:
    # Block-diagonal 2D rotation R = [[a, -b], [b, a]] commutes with scaled rotation S = [[u, -v], [v, u]]
    r_mat = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    s_mat = [[Fraction(2), Fraction(-1)], [Fraction(1), Fraction(2)]]
    sr = mat_mul(s_mat, r_mat)
    rs = mat_mul(r_mat, s_mat)
    assert sr == rs
    return {"commutator_zero": True}


def check_rank_codimension_and_margin() -> dict:
    # H - 1 <= (d - r)*(k_OV - r)
    cases = [(4, 8, 8, 2), (8, 16, 16, 4), (12, 32, 32, 8)]
    for h, d, k_ov, r in cases:
        assert h - 1 <= (d - r) * (k_ov - r)
    return {"rank_codim_cases": len(cases)}


def main() -> None:
    c1 = check_ov_gauge_and_swiglu_scaling()
    c2 = check_rotary_commutator_gauge()
    c3 = check_rank_codimension_and_margin()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
