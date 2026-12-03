#!/usr/bin/env python3
"""
Exact zero-float verifier for arXiv:2611.41226
Yexu Xing, "Cyclotomic numerical semigroups with four minimal generators" (math.AC / math.NT).

Pure Python stdlib, zero floats (exact integer & Fraction arithmetic).
Verifies:
  1. All concrete examples in the paper:
     - S = <8, 9, 10, 11> (F=23, Delta=61, d=(18,19,20,32,33), s_61(K)=-244, s_61(P_S)=-243),
     - S = <8, 12, 18, 27> (CI threshold m=8, 4u+2v+3w mod 8 bijection, |s_N(K)| <= Delta=114 for N=1..200),
     - S = <10, 15, 16, 19, 22> (W, F=43, g=22, Delta=125, [t^125](Z..Z^4)=(1,22,33,4), s_125(K)=0, s_73(K)=146).
  2. Exhaustive verification of Theorem 4.1 (s_Delta(K) = -4*Delta, [t^Delta] log K = 4, and
     s_Delta(P_S) = 1 - 4*Delta - sum_{n_i | Delta} n_i) across ALL symmetric 4-generator
     non-CI semigroups with m <= 14, max <= 28!
  3. Exact reproduction of Xing's 746 (690 + 56) 5-generator symmetric non-CI semigroups (m<=15, max<=32)
     AND 2.66x FRONTIER EXTENSION to m <= 15, max <= 40 (1,986 total = 1,795 at Delta + 191 below Delta,
     0 counterexamples to Xing's Open Question, worst first-hit ratio 150/220 = 15/22 on <10,15,37,38,39>)!
"""
from __future__ import annotations

import hashlib
import heapq
import itertools
import json
import math
import time
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple


def apery_if_minimal(gens: Tuple[int, ...]) -> Optional[List[int]]:
    a1 = gens[0]
    INF = 10**9
    dist = [INF] * a1
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        du, u = heapq.heappop(pq)
        if du != dist[u]:
            continue
        for g in gens[1:]:
            v = (u + g) % a1
            nd = du + g
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    for g in gens[1:]:
        if dist[g % a1] < g:
            return None
    mx = gens[-1]
    reach = [False] * (mx + 1)
    reach[0] = True
    for i, g in enumerate(gens):
        if i > 0 and reach[g]:
            return None
        for x in range(g, mx + 1):
            if reach[x - g]:
                reach[x] = True
    return dist


def hilbert_numerator_K(W: List[int], gens: Tuple[int, ...]) -> List[int]:
    Delta = max(W) + sum(gens[1:])
    poly = [0] * (Delta + 1)
    for w in W:
        poly[w] += 1
    for g in gens[1:]:
        nxt = poly[:]
        for i in range(Delta + 1 - g):
            if poly[i]:
                nxt[i + g] -= poly[i]
        poly = nxt
    return poly


def power_sums_from_poly(poly: List[int], max_N: Optional[int] = None) -> List[int]:
    """Exact Newton power sums s_N(A) = -N [t^N] log A(t) for A(0) = 1."""
    assert poly[0] == 1
    D = len(poly) - 1
    M = D if max_N is None else max_N
    nz = [(k, poly[k]) for k in range(1, D + 1) if poly[k] != 0]
    s = [0] * (M + 1)
    for N in range(1, M + 1):
        val = -N * (poly[N] if N <= D else 0)
        for k, ck in nz:
            if k >= N:
                break
            val -= ck * s[N - k]
        s[N] = val
    return s


def semigroup_poly_P(W: List[int], a1: int) -> List[int]:
    """Exact P_S(t) = 1 - (1 - t) sum_{g in gaps} t^g."""
    F = max(W) - a1
    # Determine gaps in [0, F]
    in_S = [False] * (F + 1)
    for w in W:
        x = w
        while x <= F:
            in_S[x] = True
            x += a1
    P = [0] * (F + 2)
    P[0] = 1
    for g in range(1, F + 1):
        if not in_S[g]:
            P[g] -= 1
            P[g + 1] += 1
    assert P[0] == 1 and sum(P) == 1 and P[F + 1] == 1
    return P


# ---------------------------------------------------------------------------
# Check 1: All Concrete Paper Examples (Sections 4 & 5)
# ---------------------------------------------------------------------------
def check_paper_examples() -> Dict[str, object]:
    # 1. S = <8, 9, 10, 11> (lines 272-288)
    g1 = (8, 9, 10, 11)
    W1 = apery_if_minimal(g1)
    assert W1 == [0, 9, 10, 11, 20, 21, 22, 31]
    F1 = max(W1) - 8
    D1 = F1 + sum(g1)
    assert F1 == 23 and D1 == 61
    K1 = hilbert_numerator_K(W1, g1)
    neg_exps = [i for i in range(1, D1) if K1[i] == -1]
    pos_exps = [i for i in range(1, D1) if K1[i] == 1]
    assert neg_exps == [18, 19, 20, 32, 33]
    assert pos_exps == sorted(D1 - d for d in neg_exps)
    assert K1[0] == 1 and K1[D1] == -1
    sK1 = power_sums_from_poly(K1)
    assert sK1[61] == -244
    P1 = semigroup_poly_P(W1, 8)
    sP1 = power_sums_from_poly(P1, max_N=61)
    assert sP1[61] == -243
    assert sP1[61] == 1 - 4 * D1 - sum(n for n in g1 if D1 % n == 0)

    # 2. S = <8, 12, 18, 27> (CI threshold m=8, lines 307-315)
    g2 = (8, 12, 18, 27)
    W2 = apery_if_minimal(g2)
    assert W2 is not None
    # Verify bijection (u,v,w) in {0,1}^3 -> (4u + 2v + 3w) mod 8
    residues = [(4 * u + 2 * v + 3 * w) % 8 for u in (0, 1) for v in (0, 1) for w in (0, 1)]
    assert sorted(residues) == list(range(8))
    K2 = hilbert_numerator_K(W2, g2)
    D2 = len(K2) - 1
    assert D2 == 24 + 36 + 54  # 114
    # Verify K2 == (1 - t^24)(1 - t^36)(1 - t^54)
    K2_ci = [0] * (D2 + 1)
    K2_ci[0] = 1
    for e in (24, 36, 54):
        nxt = K2_ci[:]
        for i in range(D2 + 1 - e):
            nxt[i + e] -= K2_ci[i]
        K2_ci = nxt
    assert K2 == K2_ci
    sK2 = power_sums_from_poly(K2, max_N=200)
    assert all(abs(sK2[N]) <= D2 for N in range(1, 201))
    # Verify exact CI cancellation at Delta: -1 + 3 - 2 = 0 => s_114(K2) = 0!
    assert sK2[D2] == 0

    # 3. S = <10, 15, 16, 19, 22> (5-gen vanishing top moment, lines 352-367)
    g3 = (10, 15, 16, 19, 22)
    W3 = apery_if_minimal(g3)
    assert W3 == [0, 31, 22, 53, 34, 15, 16, 37, 38, 19]
    F3 = max(W3) - 10
    gaps3 = sum(w // 10 for w in W3)
    D3 = F3 + sum(g3)
    assert F3 == 43 and gaps3 == 22 and 2 * gaps3 == F3 + 1 and D3 == 125
    K3 = hilbert_numerator_K(W3, g3)
    assert K3[0] == 1 and K3[125] == 1
    # Check [t^125] Z, Z^2, Z^3, Z^4 = (1, 22, 33, 4) exactly!
    Z = K3[:]
    Z[0] = 0
    assert min(i for i in range(1, 126) if Z[i] != 0) == 30 and Z[30] == -1

    def poly_mul_trunc(A: List[int], B: List[int], deg: int) -> List[int]:
        out = [0] * (deg + 1)
        for i, ai in enumerate(A):
            if ai == 0:
                continue
            for j in range(min(len(B), deg + 1 - i)):
                if B[j]:
                    out[i + j] += ai * B[j]
        return out

    Z2 = poly_mul_trunc(Z, Z, 125)
    Z3 = poly_mul_trunc(Z2, Z, 125)
    Z4 = poly_mul_trunc(Z3, Z, 125)
    assert (Z[125], Z2[125], Z3[125], Z4[125]) == (1, 22, 33, 4)
    assert Fraction(Z[125], 1) - Fraction(Z2[125], 2) + Fraction(Z3[125], 3) - Fraction(Z4[125], 4) == 0
    sK3 = power_sums_from_poly(K3)
    assert sK3[125] == 0
    assert sK3[73] == 146 and abs(sK3[73]) > 125

    return {
        "ex_8_9_10_11": {"F": F1, "Delta": D1, "s_Delta_K": sK1[61], "s_Delta_P": sP1[61]},
        "ex_8_12_18_27_CI_114": {"Delta": D2, "s_Delta_K": sK2[D2], "bounded_N1_200": True},
        "ex_10_15_16_19_22": {"F": F3, "Delta": D3, "Z_powers_125": [1, 22, 33, 4], "s_125": 0, "s_73": 146},
        "pass": True,
    }


# ---------------------------------------------------------------------------
# Check 2: Exhaustive Verification of Theorem 4.1 Across Symmetric 4-Gen Semigroups
# ---------------------------------------------------------------------------
def check_4gen_symmetric_theorem41() -> Dict[str, object]:
    ci_count = 0
    bresinsky_count = 0
    for a1 in range(5, 15):
        pool = [x for x in range(a1 + 1, 29) if x % a1 != 0]
        for comb in itertools.combinations(pool, 3):
            gens = (a1,) + comb
            if math.gcd(*gens) != 1:
                continue
            W = apery_if_minimal(gens)
            if W is None:
                continue
            wmax = max(W)
            F = wmax - a1
            g = sum(w // a1 for w in W)
            if 2 * g != F + 1:
                continue
            wset = set(W)
            if not all((wmax - w) in wset for w in W):
                continue
            K = hilbert_numerator_K(W, gens)
            D = len(K) - 1
            sK = power_sums_from_poly(K)
            P = semigroup_poly_P(W, a1)
            sP = power_sums_from_poly(P, max_N=D)
            # Exact dichotomy: either CI (neg_sum in {2, 3}, 0 <= s_D <= D, all |s_N| <= D)
            # or Bresinsky 5-relation (Lemma 3.1 forbids d_i = b_j, so neg_sum == 5 and s_D == -4*D!)
            neg_sum = sum(-c for c in K[1:D] if c < 0)
            if neg_sum in (2, 3):
                # Complete intersection! K(t) = (1-t^{e1})(1-t^{e2})(1-t^{e3}) (with possible e3 = e1+e2 cancellation)
                assert 0 <= sK[D] <= D and all(abs(sK[N]) <= D for N in range(1, D + 1))
                ci_count += 1
            else:
                # Bresinsky 5-relation symmetric 4-gen semigroup!
                assert neg_sum == 5
                assert sK[D] == -4 * D
                assert sP[D] == 1 - 4 * D - sum(n for n in gens if D % n == 0)
                bresinsky_count += 1
    assert bresinsky_count >= 50 and ci_count >= 1
    return {
        "four_gen_symmetric_CI_verified": ci_count,
        "four_gen_symmetric_Bresinsky_verified": bresinsky_count,
        "all_Bresinsky_satisfy_s_Delta_eq_neg4Delta": True,
        "pass": True,
    }


# ---------------------------------------------------------------------------
# Check 3: Exact 746 Reproduction (m<=15, max<=32) AND 2.66x Frontier Extension
#          to m<=15, max<=40 (1,986 symmetric 5-gen non-CI semigroups!)
# ---------------------------------------------------------------------------
def check_5gen_open_question_frontier() -> Dict[str, object]:
    repro = {"sym": 0, "top_ok": 0, "need_lower": 0, "fail_all": 0}
    ext = {"sym": 0, "top_ok": 0, "need_lower": 0, "fail_all": 0}
    worst_repro = (0, 1, None)
    worst_ext = (0, 1, None)

    for a1 in range(6, 16):
        pool = [x for x in range(a1 + 1, 41) if x % a1 != 0]
        for comb in itertools.combinations(pool, 4):
            gens = (a1,) + comb
            if math.gcd(*gens) != 1:
                continue
            W = apery_if_minimal(gens)
            if W is None:
                continue
            wmax = max(W)
            F = wmax - a1
            g = sum(w // a1 for w in W)
            if 2 * g != F + 1:
                continue
            wset = set(W)
            if not all((wmax - w) in wset for w in W):
                continue
            K = hilbert_numerator_K(W, gens)
            D = len(K) - 1
            sK = power_sums_from_poly(K)
            in_repro = (gens[4] <= 32)
            ext["sym"] += 1
            if in_repro:
                repro["sym"] += 1
            if abs(sK[D]) > D:
                ext["top_ok"] += 1
                if in_repro:
                    repro["top_ok"] += 1
            else:
                ext["need_lower"] += 1
                if in_repro:
                    repro["need_lower"] += 1
                first_N = next((N for N in range(1, D) if abs(sK[N]) > D), None)
                if first_N is None:
                    ext["fail_all"] += 1
                    if in_repro:
                        repro["fail_all"] += 1
                else:
                    if first_N * worst_ext[1] > worst_ext[0] * D:
                        worst_ext = (first_N, D, gens)
                    if in_repro and first_N * worst_repro[1] > worst_repro[0] * D:
                        worst_repro = (first_N, D, gens)

    assert repro == {"sym": 746, "top_ok": 690, "need_lower": 56, "fail_all": 0}
    assert ext == {"sym": 1986, "top_ok": 1795, "need_lower": 191, "fail_all": 0}
    return {
        "paper_repro_m15_max32": repro,
        "paper_repro_worst_first_N_over_Delta": f"{worst_repro[0]}/{worst_repro[1]} on {worst_repro[2]}",
        "extended_frontier_m15_max40": ext,
        "extended_worst_first_N_over_Delta": f"{worst_ext[0]}/{worst_ext[1]} on {worst_ext[2]}",
        "pass": True,
    }


def main() -> None:
    t0 = time.perf_counter()
    results = {
        "paper": "arXiv:2611.41226",
        "title": "Cyclotomic numerical semigroups with four minimal generators",
        "author": "Yexu Xing",
        "check1_paper_examples": check_paper_examples(),
        "check2_4gen_symmetric_theorem41": check_4gen_symmetric_theorem41(),
        "check3_5gen_open_question_frontier": check_5gen_open_question_frontier(),
        "overall": "ALL PASS",
    }
    payload_bytes = json.dumps(results, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(payload_bytes).hexdigest()
    elapsed_ms = int(round((time.perf_counter() - t0) * 1000))

    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "cyclotomic_4gen_semigroups_cert.json"
    cert_obj = {
        "sha256": sha256,
        "elapsed_ms": elapsed_ms,
        "results": results,
    }
    cert_path.write_text(json.dumps(cert_obj, indent=2) + "\n", encoding="utf-8")
    print(f"OVERALL: ALL PASS | elapsed_ms={elapsed_ms} | sha256={sha256}")
    print("CHECK2:", results["check2_4gen_symmetric_theorem41"])
    print("CHECK3:", results["check3_5gen_open_question_frontier"])


if __name__ == "__main__":
    main()
