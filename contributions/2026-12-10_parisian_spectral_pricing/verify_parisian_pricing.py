"""Exact-Q verifier for arXiv:2612.09863 (Spectral pricing of Parisian options)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def max_run_below(path: list[int], B: int) -> tuple[int, int]:
    """Return (cum_time_below, max_continuous_run_below) on unit-step discrete path."""
    cum = 0
    cur = 0
    best = 0
    for s in path:
        if s < B:
            cum += 1
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return cum, best


def check_parisian_price_ordering() -> dict:
    paths = [
        ([10, 9, 8, 9, 10, 11], Fraction(1, 5), Fraction(2, 1)),
        ([10, 8, 7, 11, 8, 7], Fraction(1, 5), Fraction(3, 1)),
        ([10, 9, 8, 7, 9, 10], Fraction(1, 5), Fraction(4, 1)),
        ([10, 11, 12, 11, 9, 10], Fraction(1, 5), Fraction(5, 1)),
        ([9, 8, 7, 6, 8, 12], Fraction(1, 5), Fraction(6, 1)),
    ]
    B = 10
    L = 3
    D_low = 6
    disc = Fraction(19, 20)
    V_cum = Fraction(0)
    V_con = Fraction(0)
    V_D = Fraction(0)
    dominance_violations = 0

    for path, prob, payoff in paths:
        cum, run = max_run_below(path, B)
        assert run <= cum
        alive_D = 1 if min(path) > D_low else 0
        alive_cum = 1 if (alive_D and cum < L) else 0
        alive_con = 1 if (alive_D and run < L) else 0
        if not (0 <= alive_cum <= alive_con <= alive_D):
            dominance_violations += 1
        V_cum += disc * prob * payoff * alive_cum
        V_con += disc * prob * payoff * alive_con
        V_D += disc * prob * payoff * alive_D

    assert dominance_violations == 0
    assert Fraction(0) <= V_cum <= V_con <= V_D
    return {
        "V_cum": str(V_cum),
        "V_con": str(V_con),
        "V_D": str(V_D),
        "dominance_violations": dominance_violations,
    }


def mat_mul_2x2(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def det_2x2(A: list[list[Fraction]]) -> Fraction:
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def check_schur_reduction_2x2() -> dict:
    A_II = [[Fraction(5, 2), Fraction(-1, 2)], [Fraction(0, 1), Fraction(3, 1)]]
    A_IC = [[Fraction(1, 2), Fraction(1, 4)], [Fraction(-1, 3), Fraction(2, 3)]]
    B_CI = [[Fraction(2, 1), Fraction(-1, 1)], [Fraction(1, 2), Fraction(3, 2)]]
    B_CC = [[Fraction(4, 1), Fraction(1, 1)], [Fraction(1, 1), Fraction(3, 1)]]
    detB = det_2x2(B_CC)
    assert detB == Fraction(11, 1)
    B_CC_inv = [
        [B_CC[1][1] / detB, -B_CC[0][1] / detB],
        [-B_CC[1][0] / detB, B_CC[0][0] / detB],
    ]
    prod = mat_mul_2x2(B_CC, B_CC_inv)
    assert prod == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]

    K = mat_mul_2x2(B_CC_inv, B_CI)
    u_I = [Fraction(3, 2), Fraction(-1, 4)]
    u_C = [-(K[0][0] * u_I[0] + K[0][1] * u_I[1]), -(K[1][0] * u_I[0] + K[1][1] * u_I[1])]
    res0 = B_CI[0][0] * u_I[0] + B_CI[0][1] * u_I[1] + B_CC[0][0] * u_C[0] + B_CC[0][1] * u_C[1]
    res1 = B_CI[1][0] * u_I[0] + B_CI[1][1] * u_I[1] + B_CC[1][0] * u_C[0] + B_CC[1][1] * u_C[1]
    assert res0 == 0 and res1 == 0

    S_IC_K = mat_mul_2x2(A_IC, K)
    schur = [[A_II[i][j] - S_IC_K[i][j] for j in range(2)] for i in range(2)]
    full_0 = A_II[0][0] * u_I[0] + A_II[0][1] * u_I[1] + A_IC[0][0] * u_C[0] + A_IC[0][1] * u_C[1]
    red_0 = schur[0][0] * u_I[0] + schur[0][1] * u_I[1]
    assert full_0 == red_0
    return {"det_B_CC": str(detB), "schur_rhs_0": str(red_0)}


def check_layer_transfer_symplectic() -> dict:
    params = [
        (Fraction(3, 5), Fraction(4, 5), Fraction(2, 1)),
        (Fraction(5, 13), Fraction(12, 13), Fraction(3, 2)),
        (Fraction(8, 17), Fraction(15, 17), Fraction(7, 4)),
    ]
    T_total = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    for c, s, w in params:
        assert c * c + s * s == 1
        Ti = [[c, s / w], [-w * s, c]]
        assert det_2x2(Ti) == 1
        T_total = mat_mul_2x2(Ti, T_total)
    assert det_2x2(T_total) == 1
    return {
        "layers": len(params),
        "det_total": str(det_2x2(T_total)),
        "T00": str(T_total[0][0]),
        "T11": str(T_total[1][1]),
    }


def main() -> None:
    results = {
        "paper": "arXiv:2612.09863",
        "check_1_parisian_ordering": check_parisian_price_ordering(),
        "check_2_schur_reduction": check_schur_reduction_2x2(),
        "check_3_layer_transfer": check_layer_transfer_symplectic(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
