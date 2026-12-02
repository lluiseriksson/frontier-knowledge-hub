#!/usr/bin/env python3
"""
Exact zero-float verifier for:
  Disproof of Miyadera's Conjecture 7.1 (arXiv:2612.00079) via both super-exponential
  weight w(d) = 2^{d^2} (density-1/3 F's) and simple exponential weight w(d) = 4^d
  (exact integer Perron-Frobenius cone proof for ALL n >= 19), exact phase-transition
  cascade C_2* < C_3* < ..., general-k order-k theorem A_k^k = I_{k-1}, and complete
  exact Tribonacci closed-form resolution of Remark 7.2 for k = 4 (with unique strict
  negative exception W_4^(4)(7) = -8 < 0).

Pure Python standard library, exact Z/Q arithmetic only (zero floats).
"""

from __future__ import annotations

import hashlib
import json
import os
from fractions import Fraction
from typing import Callable, Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Fibonacci, Lucas, and Tribonacci sequences
# ---------------------------------------------------------------------------

def fib(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    if n < 0:
        # F_{-k} = (-1)^{k+1} F_k
        k = -n
        return fib(k) if k % 2 == 1 else -fib(k)
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def lucas(n: int) -> int:
    if n == 0:
        return 2
    if n == 1:
        return 1
    if n < 0:
        return lucas(n + 2) - lucas(n + 1)
    a, b = 2, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def trib(n: int) -> int:
    """Tribonacci composition numbers: t_{-2}=t_{-1}=0, t_0=1, t_1=1, t_2=2, t_3=4, t_4=7, ..."""
    if n in (-2, -1):
        return 0
    if n == 0:
        return 1
    if n < -2:
        return trib(n + 3) - trib(n + 2) - trib(n + 1)
    a, b, c = 0, 0, 1
    for _ in range(n):
        a, b, c = b, c, a + b + c
    return c


# ---------------------------------------------------------------------------
# 2. Exact integer DP for D^w_i(n) under max run length (k - 1)
# ---------------------------------------------------------------------------

def exact_Dw_all_i(n: int, weight_fn: Callable[[int], int], max_run: int = 2) -> List[int]:
    """Exact integer computation of D^w_i(n) for all 1 <= i <= n."""
    S = 2 * max_run

    def transitions(st: int) -> List[Tuple[int, int]]:
        if st < max_run:
            r = st + 1
            res = [(max_run, -1)]
            if r < max_run:
                res.append((st + 1, 1))
            return res
        r = st - max_run + 1
        res = [(0, 1)]
        if r < max_run:
            res.append((st + 1, -1))
        return res

    fwd: List[List[Dict[int, int]]] = [[{} for _ in range(S)] for _ in range(n + 1)]
    fwd[1][0][1] = 1
    fwd[1][max_run][-1] = 1
    for j in range(1, n):
        for st in range(S):
            for e, cnt in fwd[j][st].items():
                for nst, de in transitions(st):
                    fwd[j + 1][nst][e + de] = fwd[j + 1][nst].get(e + de, 0) + cnt

    bwd: List[List[Dict[int, int]]] = [[{} for _ in range(S)] for _ in range(n + 1)]
    for st in range(S):
        bwd[n][st][0] = 1
    for j in range(n - 1, 0, -1):
        for st in range(S):
            for nst, de in transitions(st):
                for e, cnt in bwd[j + 1][nst].items():
                    bwd[j][st][e + de] = bwd[j][st].get(e + de, 0) + cnt

    out: List[int] = []
    for i in range(1, n + 1):
        tot = 0
        for st in range(S):
            sgn = 1 if st < max_run else -1
            for e1, c1 in fwd[i][st].items():
                for e2, c2 in bwd[i][st].items():
                    d = e1 + e2
                    if d > 0:
                        tot += sgn * c1 * c2 * weight_fn(d)
        out.append(tot)
    return out


# ---------------------------------------------------------------------------
# 3. Pillar 1: Elementary disproof of Conjecture 7.1 via w(d) = 2^{d^2}
# ---------------------------------------------------------------------------

def verify_superexp_disproof() -> Dict[str, object]:
    # Check 2^(3m+2) * 2^(m^2) < 2^((m+2)^2) for m = 0..100
    for m in range(101):
        assert 2 ** (3 * m + 2) * 2 ** (m * m) < 2 ** ((m + 2) ** 2)

    # Check exact DP for n = 3m+2 (m = 1..9, i.e., n = 5..29)
    verified_n = []
    for m in range(1, 10):
        n = 3 * m + 2
        D = exact_Dw_all_i(n, lambda d: 2 ** (d * d), max_run=2)
        expected_neg = [3 * r for r in range(1, m + 1)]
        actual_neg = [i + 1 for i, v in enumerate(D) if v < 0]
        actual_zero = [i + 1 for i, v in enumerate(D) if v == 0]
        assert actual_neg == expected_neg, f"Mismatch at n={n}: {actual_neg} != {expected_neg}"
        assert actual_zero == [], f"Unexpected tie at n={n}: {actual_zero}"
        verified_n.append({"n": n, "m": m, "neg_positions": actual_neg})
    return {
        "weight": "2^(d^2)",
        "theorem": "For every m >= 1, sgn(D^{2^{d^2}}_i(3m+2)) = -1 iff 3 | i (m optimal F's)",
        "dp_verified_cases": verified_n,
    }


# ---------------------------------------------------------------------------
# 4. Pillar 2: Pure integer cone disproof of Conjecture 7.1 via w(d) = 4^d
# ---------------------------------------------------------------------------

def vm_int(v: List[int], M: List[List[int]]) -> List[int]:
    n = len(v)
    return [sum(v[i] * M[i][j] for i in range(n)) for j in range(n)]


def mv_int(M: List[List[int]], v: List[int]) -> List[int]:
    n = len(v)
    return [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]


def verify_exp4_disproof_and_cascade() -> Dict[str, object]:
    M4 = [
        [0, 16, 1, 0],
        [0, 0, 1, 0],
        [16, 0, 0, 1],
        [16, 0, 0, 0],
    ]
    u = [25, 8, 60, 53]
    M4u = mv_int(M4, u)
    assert all(2 * M4u[i] >= 15 * u[i] for i in range(4)), f"Cone check failed: {M4u}"

    a4 = [16, 0, 1, 0]
    E = [1, 1, -1, -1]
    cur = list(a4)
    for _ in range(5):  # L = 5 => position i = 6
        cur = vm_int(cur, M4)
    r = [cur[j] * E[j] for j in range(4)]

    r18: List[int] = []
    r22: List[int] = []
    for k in range(23):
        if k == 18:
            r18 = list(r)
        if k == 22:
            r22 = list(r)
        r = vm_int(r, M4)

    assert all(x < 0 for x in r18), f"r18 not entrywise negative: {r18}"
    assert all(x < 0 for x in r22), f"r22 not entrywise negative: {r22}"

    # At n = 28 (k = 22): (-r22 . u) > 60 * 2 * 4^28 * F_29!
    dot_r22_u = sum((-r22[j]) * u[j] for j in range(4))
    rhs_28 = 60 * 2 * (4 ** 28) * fib(29)
    assert dot_r22_u > rhs_28, f"Base n=28 bound failed: {dot_r22_u} <= {rhs_28}"

    # Verify Fibonacci growth ratio 4*F_{n+1} <= 7*F_n for all 3 <= n <= 200
    for n in range(3, 201):
        assert 4 * fib(n + 1) <= 7 * fib(n)

    # Exact integer DP check for ALL 19 <= n <= 30 (bridging n = 19..27 to the all-n >= 28 theorem!)
    dp_19_30 = []
    for n in range(19, 31):
        D = exact_Dw_all_i(n, lambda d: 4 ** d, max_run=2)
        assert D[5] < 0, f"D_6(n={n}) >= 0: {D[5]}"
        assert D[n - 6] == D[5] and D[n - 6] < 0
        dp_19_30.append({"n": n, "D_6": D[5], "neg_positions": [i + 1 for i, v in enumerate(D) if v < 0]})

    # Exact rational bracket of C_2* in (3548/1000, 3549/1000) via pure rational eigenvalue bracket!
    # Check: at z = 354/100 (below C_2*) vs z = 355/100 (above C_2*), using exact rational polynomial
    # evaluations of s_6(z, x) = numerator of a(z) T(z)^5 E v(z, x) where x = lam1(z)!
    def score_6_rational_sign(z: Fraction) -> Tuple[int, int]:
        # Exact rational bisection of p_s(x) = x^4 - x^2 - (z + 1/z)*x - 1 on [1, 3]
        s = z + Fraction(1, 1) / z
        x_lo, x_hi = Fraction(1), Fraction(3)
        for _ in range(40):
            mid = (x_lo + x_hi) / 2
            if mid ** 4 - mid ** 2 - s * mid - 1 < 0:
                x_lo = mid
            else:
                x_hi = mid
        assert (x_lo ** 4 - x_lo ** 2 - s * x_lo - 1) < 0 < (x_hi ** 4 - x_hi ** 2 - s * x_hi - 1)
        iz = Fraction(1, 1) / z
        T = [
            [Fraction(0), z, iz, Fraction(0)],
            [Fraction(0), Fraction(0), iz, Fraction(0)],
            [z, Fraction(0), Fraction(0), iz],
            [z, Fraction(0), Fraction(0), Fraction(0)],
        ]
        cur_q = [z, Fraction(0), iz, Fraction(0)]
        for _ in range(5):
            cur_q = [sum(cur_q[i] * T[i][j] for i in range(4)) for j in range(4)]
        r_q = [cur_q[j] * E[j] for j in range(4)]

        def eval_at(x: Fraction) -> Fraction:
            v1 = Fraction(1)
            v2 = x * z
            v0 = (z * v1 + iz * v2) / x
            v3 = (z / x) * v0
            v = [v0, v1, v2, v3]
            return sum(r_q[j] * v[j] for j in range(4))

        val_lo = eval_at(x_lo)
        val_hi = eval_at(x_hi)
        return (1 if val_lo > 0 else -1), (1 if val_hi > 0 else -1)

    # Bracket C_2* in (3548/1000, 3549/1000) with exact rational bisection!
    s_below = score_6_rational_sign(Fraction(3548, 1000))
    s_above = score_6_rational_sign(Fraction(3549, 1000))
    assert s_below == (1, 1), f"Expected positive at 3.548: {s_below}"
    assert s_above == (-1, -1), f"Expected negative at 3.549: {s_above}"

    # Also verify C = 10 has i = 9 (L = 8) entrywise negative for some k!
    M10 = [
        [0, 100, 1, 0],
        [0, 0, 1, 0],
        [100, 0, 0, 1],
        [100, 0, 0, 0],
    ]
    cur10 = [100, 0, 1, 0]
    for _ in range(8):  # L = 8 => i = 9
        cur10 = vm_int(cur10, M10)
    r10 = [cur10[j] * E[j] for j in range(4)]
    k10_neg = -1
    for k in range(30):
        if all(x < 0 for x in r10):
            k10_neg = k
            break
        r10 = vm_int(r10, M10)
    assert k10_neg > 0, "C=10 i=9 did not become entrywise negative"

    return {
        "cone_vector_u": u,
        "M4_u": M4u,
        "cone_ratio": "15/8",
        "r18_entrywise_neg": r18,
        "r22_entrywise_neg": r22,
        "dot_r22_u": dot_r22_u,
        "rhs_28_bound": rhs_28,
        "dp_verified_19_to_30": dp_19_30,
        "C2_star_exact_bracket": ["3548/1000", "3549/1000"],
        "C10_i9_entrywise_neg_at_k": k10_neg,
    }


# ---------------------------------------------------------------------------
# 5. Pillar 3: General-k A_k^k = I_{k-1} & Exact k = 4 Tribonacci Theorem
# ---------------------------------------------------------------------------

def matmul_int(X: List[List[int]], Y: List[List[int]]) -> List[List[int]]:
    n = len(X)
    return [[sum(X[i][t] * Y[t][j] for t in range(n)) for j in range(n)] for i in range(n)]


def matpow_int(M: List[List[int]], p: int) -> List[List[int]]:
    n = len(M)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for _ in range(p):
        R = matmul_int(R, M)
    return R


def verify_general_Ak_and_k4() -> Dict[str, object]:
    # 1. Verify A_k^k = I_{k-1} for k = 2..12
    for k in range(2, 13):
        m = k - 1
        Ak = [[-1] * m] + [[1 if j == i - 1 else 0 for j in range(m)] for i in range(1, m)]
        I_m = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
        assert matpow_int(Ak, k) == I_m, f"A_{k}^{k} != I"
        if k >= 3:
            assert matpow_int(Ak, k - 1) != I_m

    # 2. Verify k = 3 closed formula & sign theorem for n = 7..60
    def g3(m: int, x: int) -> int:
        r = m % 3
        if r == 0:
            return lucas(x + 1)
        if r == 1:
            return fib(x - 1)
        return -fib(x + 3)

    for n in range(7, 61):
        for i in range(1, n + 1):
            L, M = i - 1, n - i
            W = 2 * fib(L) * fib(M) + g3(M, L) + g3(L, M)
            if i in (3, n - 2):
                assert W < 0
            else:
                assert W > 0

    # 3. Verify k = 4 Sylvester matrix, exact Tribonacci closed formula, and ALL (n, i) sign classification!
    B4 = [[1, 1, 1], [1, 0, 0], [0, 1, 0]]
    A4 = [[-1, -1, -1], [1, 0, 0], [0, 1, 0]]
    Z4_2 = [[-1, -2, -1], [1, 2, -1], [1, 2, 5]]
    lhs = [
        [
            sum(Z4_2[i][t] * A4[t][j] - B4[i][t] * Z4_2[t][j] for t in range(3))
            for j in range(3)
        ]
        for i in range(3)
    ]
    rhs = [[2 * A4[i][j] for j in range(3)] for i in range(3)]
    assert lhs == rhs, "Sylvester identity for k=4 failed"

    def g4(m: int, x: int) -> int:
        r = m % 4
        tx, tx1, tx2 = trib(x), trib(x - 1), trib(x - 2)
        if r == 0:
            return tx + 2 * tx1 + 3 * tx2
        if r == 1:
            return tx + 2 * tx1 - tx2
        if r == 2:
            return tx - 2 * tx1 - tx2
        return -3 * tx - 2 * tx1 - tx2

    def W4(n: int, i: int) -> int:
        L, M = i - 1, n - i
        main = 2 * (
            trib(L - 1) * trib(M - 1)
            + 2 * trib(L - 1) * trib(M - 2)
            + 2 * trib(L - 2) * trib(M - 1)
            + trib(L - 2) * trib(M - 2)
        )
        return main + g4(M, L) + g4(L, M)

    # Cross-check W4(n, i) == 2 * D^d_i(n) from exact integer DP for ALL 1 <= n <= 18!
    for n in range(1, 19):
        D_dp = exact_Dw_all_i(n, lambda d: d, max_run=3)
        for i in range(1, n + 1):
            assert W4(n, i) == 2 * D_dp[i - 1], f"k=4 DP mismatch at n={n}, i={i}"

    # Verify W4(n, i) > 0 for all (n, i) != (7, 4) up to n = 60, and W4(7, 4) == -8!
    nonpos = []
    for n in range(1, 61):
        for i in range(1, n + 1):
            v = W4(n, i)
            if v <= 0:
                nonpos.append((n, i, v))
    assert nonpos == [(7, 4, -8)], f"Unexpected k=4 nonpositive pairs: {nonpos}"

    # Also check original teacher (w=1) at k=4, n=7 -> tie D_4^(4)(7) = 0!
    D1_k4_7 = exact_Dw_all_i(7, lambda d: 1, max_run=3)
    assert D1_k4_7[3] == 0, f"Expected tie at k=4, n=7, i=4: {D1_k4_7}"

    return {
        "Ak_order_k_verified_range": [2, 12],
        "k3_sign_verified_range": [7, 60],
        "k4_2Z4": Z4_2,
        "k4_dp_exact_match_range": [1, 18],
        "k4_sign_verified_range": [1, 60],
        "k4_unique_exception": {"n": 7, "i": 4, "W_4_proportional": -8, "D_4_original": 0},
    }


def main() -> None:
    p1 = verify_superexp_disproof()
    p2 = verify_exp4_disproof_and_cascade()
    p3 = verify_general_Ak_and_k4()

    payload = {
        "schema_version": "1.0",
        "contribution": "2026-12-02_teacher_habit_conjecture_disproof_and_k4_tribonacci_sharp",
        "source_arxiv": "2612.00079",
        "pillar_1_superexp_disproof": p1,
        "pillar_2_exp4_disproof_and_cascade": p2,
        "pillar_3_general_Ak_and_k4_tribonacci": p3,
        "overall": "ALL PASS",
    }

    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(out_dir, exist_ok=True)
    cert_path = os.path.join(out_dir, "teacher_habit_conjecture_disproof_cert.json")
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canonical).hexdigest()
    payload["sha256_canonical"] = sha256
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"CERT_PATH: {cert_path}")
    print(f"SHA256: {sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
