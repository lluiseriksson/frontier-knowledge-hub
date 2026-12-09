#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10334 (MimoGramChannelMatrix)."""

from fractions import Fraction
import hashlib
import json


def matmul(a: list, b: list) -> list:
    rows, inner, cols = len(a), len(b), len(b[0])
    assert len(a[0]) == inner
    return [[sum(a[i][k] * b[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def transpose(a: list) -> list:
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def det2(m: list) -> Fraction:
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def det3(m: list) -> Fraction:
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def add_eye(n: int, scale: Fraction, m: list) -> list:
    return [[(Fraction(1, 1) if i == j else Fraction(0, 1)) + scale * m[i][j] for j in range(n)] for i in range(n)]


def check_gram_channel_equivalence() -> dict:
    # Check 1: S_n = (1/n) T_1 X T_2 X^T T_1^T vs H_n = (1/sqrt(n)) T_1 X T_2^{1/2} exact det equivalence
    # Set T_2 = M_2 * M_2^T cleanly on Q so both factors are exact rationals
    n = 3
    rho = Fraction(2, 5)
    t1 = [[Fraction(1, 1), Fraction(1, 2)], [Fraction(0, 1), Fraction(2, 1)]]
    x = [[Fraction(1, 1), Fraction(-1, 1), Fraction(2, 1)], [Fraction(0, 1), Fraction(1, 1), Fraction(1, 1)]]
    m2 = [[Fraction(2, 1), Fraction(0, 1), Fraction(1, 1)], [Fraction(0, 1), Fraction(1, 1), Fraction(1, 1)], [Fraction(1, 1), Fraction(1, 1), Fraction(2, 1)]]
    t2 = matmul(m2, transpose(m2))
    # Scaled S_n = (1/n) * T_1 * X * T_2 * X^T * T_1^T
    t1_x_m2 = matmul(matmul(t1, x), m2)
    h_ht = [[v / Fraction(n, 1) for v in row] for row in matmul(t1_x_m2, transpose(t1_x_m2))]
    s_n = [[v / Fraction(n, 1) for v in row] for row in matmul(matmul(matmul(matmul(t1, x), t2), transpose(x)), transpose(t1))]
    assert h_ht == s_n
    d_lhs = det2(add_eye(2, rho, h_ht))
    d_rhs = det2(add_eye(2, rho, s_n))
    assert d_lhs == d_rhs and d_lhs > Fraction(1, 1)
    return {"det_i_plus_rho_sn": str(d_lhs)}


def check_weinstein_aronszajn_sylvester() -> dict:
    # Check 2: det(I_2 + rho A A^T) == det(I_3 + rho A^T A) for rectangular 2x3 MIMO H
    rho = Fraction(3, 4)
    a = [[Fraction(1, 2), Fraction(-1, 1), Fraction(1, 3)], [Fraction(1, 1), Fraction(2, 3), Fraction(-1, 2)]]
    at = transpose(a)
    d2 = det2(add_eye(2, rho, matmul(a, at)))
    d3 = det3(add_eye(3, rho, matmul(at, a)))
    assert d2 == d3 and d2 > Fraction(1, 1)
    return {"sylvester_det": str(d2)}


def check_psd_trace_det_bound() -> dict:
    # Check 3: For 2x2 PSD matrix M = G^T G, det(I + rho M) = 1 + rho tr(M) + rho^2 det(M) >= 1 + rho tr(M)
    g = [[Fraction(3, 2), Fraction(1, 2)], [Fraction(0, 1), Fraction(2, 1)]]
    m = matmul(transpose(g), g)
    rho = Fraction(1, 2)
    lhs = det2(add_eye(2, rho, m))
    tr_m = m[0][0] + m[1][1]
    det_m = det2(m)
    rhs = Fraction(1, 1) + rho * tr_m + (rho * rho) * det_m
    assert lhs == rhs >= Fraction(1, 1) + rho * tr_m and det_m >= 0
    return {"det_i_rho_m": str(lhs), "trace_m": str(tr_m)}


def main() -> None:
    c1 = check_gram_channel_equivalence()
    c2 = check_weinstein_aronszajn_sylvester()
    c3 = check_psd_trace_det_bound()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
