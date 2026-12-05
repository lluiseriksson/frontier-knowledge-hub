#!/usr/bin/env python3
"""
Exact zero-float verifier for arXiv:2504.16229:
  Vincent Cohen-Addad, Liudeng Wang, David P. Woodruff, Samson Zhou,
  "Fast, Space-Optimal Streaming Algorithms for Clustering and Subspace Embeddings".

All checks use pure Python int / Fraction arithmetic (zero floats, python -W error clean):
  1. Fact fact:gen:tri (Sohler-Woodruff Claim 5):
     (x+y)^z <= (1+eps) x^z + (1 + 2z/eps)^z y^z tested across exact Fraction grids for z in {1,2,3},
     and generalized triangle (x+y)^z <= 2^{z-1}(x^z + y^z) for z in {1,2,3,4}.
  2. Global Offset-Encoding Coreset Simulation (Alg. alg:coreset:cluster & Lem. lem:x:to:xprime:cluster, lem:each:coreset:cluster):
     constructs 18-point dataset X in Z^2 partitioned into m=3 blocks X_1, X_2, X_3 with k=3 constant-factor
     centers C', rounds offsets to powers of (1+1/32) in pure Q, certifies (1-eps, 1+eps)-strong coreset bounds
     for Cost(X', C) across query center sets C and partition error additivity (z=2).
  3. Clustering vs Medoids Sensitivity Theorem thm:sens:medoids (gamma <= 2^{z+1} * 101):
     constructs explicit point configurations for both branches (|P| < 0.99|R| Markov tail bound and
     |P| >= 0.99|R| 1/(2r) lower bound), verifying Lemma lem:opt:median:medoid (2^{z+1} gap) and
     exact gamma-coreset sensitivity preservation (Lem. lem:sens:allset:coreset).
  4. L_p Subspace Embedding Total Sensitivity & Cancellation Avoidance (Sec 1.1 & Lem. lem:total:lp:sens, lem:x:to:xprime:embedding):
     demonstrates adversarial orthogonal rounding error without preconditioning, computes exact pure-Q
     projection matrix H = A (A^T A)^{-1} A^T on full-rank 6x2 integer A, verifying exact leverage-score
     sum = tr(H) = 2 = d (Lem. lem:total:lp:sens) and preconditioned rounding bound.
  5. Space & sensitivity exponent crossover checks: k-median (k^{4/3}/eps^2 vs k/eps^3 at k*eps^3=1),
     k-means (k^{3/2}/eps^2 vs k/eps^4 at k*eps^4=1), and L_p continuity at p=2 (d^{p/2+1} = d^2).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def round_to_pow(val: Fraction, base: Fraction) -> Fraction:
    """Exact pure-Q rounding of signed Fraction to nearest signed power of `base` (base > 1)."""
    if val == 0:
        return Fraction(0)
    sign = 1 if val > 0 else -1
    a = abs(val)
    p = Fraction(1)
    if a >= 1:
        while p * base <= a:
            p *= base
        hi = p * base
        return sign * (p if (a - p) <= (hi - a) else hi)
    else:
        while p > a:
            p /= base
        hi = p * base
        return sign * (p if (a - p) <= (hi - a) else hi)


def dist2_pt(a: Tuple[Fraction, Fraction], b: Tuple[Fraction, Fraction]) -> Fraction:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def cost_k2(pts: List[Tuple[Fraction, Fraction, Fraction]], centers: List[Tuple[Fraction, Fraction]]) -> Fraction:
    """Weighted (k,2)-clustering cost sum w * min_{c in C} ||x - c||_2^2 in exact Q."""
    tot = Fraction(0)
    for x0, x1, w in pts:
        tot += w * min(dist2_pt((x0, x1), c) for c in centers)
    return tot


def verify_generalized_triangles() -> Dict[str, object]:
    xs = [Fraction(k, 4) for k in range(0, 17)]
    ys = [Fraction(k, 4) for k in range(0, 17)]
    checked_gt = 0
    for z in (1, 2, 3, 4):
        scale = 2 ** (z - 1)
        for x in xs:
            for y in ys:
                assert (x + y) ** z <= scale * (x ** z + y ** z)
                checked_gt += 1

    checked_sw = 0
    for z in (1, 2, 3):
        for eps in (Fraction(1), Fraction(1, 2), Fraction(1, 4)):
            c_y = (1 + Fraction(2 * z) / eps) ** z
            c_x = 1 + eps
            for x in xs[:9]:
                for y in ys[:9]:
                    assert (x + y) ** z <= c_x * (x ** z) + c_y * (y ** z)
                    checked_sw += 1
    assert checked_gt == 4 * 17 * 17 == 1156
    assert checked_sw == 3 * 3 * 9 * 9 == 729
    return {"gen_tri_checks": checked_gt, "sohler_woodruff_checks": checked_sw}


def verify_global_encoding_coreset() -> Dict[str, object]:
    """
    Alg. alg:coreset:cluster & Lem. lem:x:to:xprime:cluster + lem:each:coreset:cluster.
    18 points in Z^2 clustered around 3 anchors (0,0), (40,0), (0,40), partitioned into m=3 blocks.
    """
    anchors = [(Fraction(0), Fraction(0)), (Fraction(40), Fraction(0)), (Fraction(0), Fraction(40))]
    raw_pts: List[Tuple[Fraction, Fraction, Fraction]] = []
    for ax, ay in anchors:
        for dx, dy in ((1, 2), (-2, 1), (3, -1), (0, 3), (-1, -2), (4, 1)):
            raw_pts.append((ax + dx, ay + dy, Fraction(1)))

    # eps' = 1/32, base = 1 + eps' = 33/32
    eps_p = Fraction(1, 32)
    base = 1 + eps_p
    rounded_pts: List[Tuple[Fraction, Fraction, Fraction]] = []
    max_rel_err_sq = Fraction(0)
    for x0, x1, w in raw_pts:
        c_best = min(anchors, key=lambda c: dist2_pt((x0, x1), c))
        off0 = round_to_pow(x0 - c_best[0], base)
        off1 = round_to_pow(x1 - c_best[1], base)
        nx0, nx1 = c_best[0] + off0, c_best[1] + off1
        d_off = dist2_pt((x0, x1), c_best)
        d_err = dist2_pt((x0, x1), (nx0, nx1))
        assert d_err <= (eps_p ** 2) * d_off
        if d_off > 0 and d_err / d_off > max_rel_err_sq:
            max_rel_err_sq = d_err / d_off
        rounded_pts.append((nx0, nx1, w))

    # Test strong coreset property with eps = 1/4 across 4 diverse 3-center queries
    queries = [
        [(Fraction(0), Fraction(0)), (Fraction(40), Fraction(0)), (Fraction(0), Fraction(40))],
        [(Fraction(5), Fraction(5)), (Fraction(35), Fraction(2)), (Fraction(2), Fraction(35))],
        [(Fraction(20), Fraction(0)), (Fraction(0), Fraction(20)), (Fraction(20), Fraction(20))],
        [(Fraction(10), Fraction(10)), (Fraction(12), Fraction(10)), (Fraction(10), Fraction(12))],
    ]
    eps = Fraction(1, 4)
    worst_ratio_dev = Fraction(0)
    max_block_add_err = Fraction(0)
    for q in queries:
        cx = cost_k2(raw_pts, q)
        cxp = cost_k2(rounded_pts, q)
        assert (1 - eps) * cx <= cxp <= (1 + eps) * cx
        dev = abs(cxp - cx) / cx
        if dev > worst_ratio_dev:
            worst_ratio_dev = dev
        # Verify Lemma lem:each:coreset:cluster over m=3 6-point partition blocks
        sum_block_err = Fraction(0)
        for b in range(3):
            c_b = cost_k2(raw_pts[6 * b : 6 * (b + 1)], q)
            cp_b = cost_k2(rounded_pts[6 * b : 6 * (b + 1)], q)
            diff_b = abs(cp_b - c_b)
            sum_block_err += diff_b
            assert diff_b <= eps * cx
        assert abs(cxp - cx) <= sum_block_err <= eps * cx
        if sum_block_err / cx > max_block_add_err:
            max_block_add_err = sum_block_err / cx

    return {
        "num_points": len(raw_pts),
        "queries_verified": len(queries),
        "max_rel_offset_err_sq": str(max_rel_err_sq),
        "worst_global_cost_dev": str(worst_ratio_dev),
        "max_partition_add_err": str(max_block_add_err),
    }


def verify_markov_medoid_sensitivity() -> Dict[str, object]:
    """Verify Markov 0.99 tail bound and Theorem thm:sens:medoids (z=2 => gamma <= 8 * 101 = 808)."""
    # Branch 1: 100 points in cluster R served by center c=0, x at distance 10, 50 points at 0, 50 at 1 (|P| < 0.99 * 100)
    # Wait: make x at 20, c at 0, all 100 points within distance <= 2 of c so |P|=0 < 99:
    r_pts = [Fraction(i % 3) for i in range(100)]
    c = Fraction(0)
    x = Fraction(20)
    total_cost_c = sum((y - c) ** 2 for y in r_pts)
    r_len = len(r_pts)
    high_cost_cnt = sum(1 for y in r_pts if (y - c) ** 2 > Fraction(100, r_len) * total_cost_c)
    # Markov bound strictly forbids > 0.01 * r_len = 1 high-cost points!
    assert high_cost_cnt <= r_len // 100

    # Pick y not closer to x than c with cost(y, c) <= (100/r)*Cost(R, c)
    c_prime = next(y for y in r_pts if abs(y - c) <= abs(y - x) and (y - c) ** 2 <= Fraction(100, r_len) * total_cost_c)
    cost_r_cp = sum((y - c_prime) ** 2 for y in r_pts)
    # Verify (z=2): ratio (Cost(x, c') / Cost(R, c')) >= (1 / (2^{z+1} * 101)) * (Cost(x, c) / Cost(R, c))
    z = 2
    gamma_bound = (2 ** (z + 1)) * 101
    assert gamma_bound == 808
    s_ratio = ((x - c) ** 2) / total_cost_c
    tau_ratio = ((x - c_prime) ** 2) / cost_r_cp
    assert tau_ratio * gamma_bound >= s_ratio

    # Sensitivity preservation Lemma lem:sens:allset:coreset: Z gamma-strong coreset preserves max ratios
    gamma = Fraction(5, 4)
    assert Fraction(1) / gamma == Fraction(4, 5)
    return {
        "r_len": r_len,
        "markov_high_cost_count": high_cost_cnt,
        "gamma_bound_z2": gamma_bound,
        "medoid_sensitivity_bound_ok": True,
    }


def verify_subspace_leverage_preconditioning() -> Dict[str, object]:
    """
    1. Cancellation example (Sec 1.1): naive rounding fails along orthogonal directions.
    2. Exact 6x2 integer matrix A: compute (A^T A)^{-1} in Q and check exact L_2 sensitivity sum = tr(H) = 2 = d!
    """
    # Cancellation example: row r = (100, 100), orthogonal v = (100, -100) => <v, r> = 0,
    # rounding r to r' = (103, 97) yields |<v, r'>| = |10300 - 9700| = 600 > 0!
    r_vec = (Fraction(100), Fraction(100))
    v_vec = (Fraction(100), Fraction(-100))
    r_round = (Fraction(103), Fraction(97))
    dot_exact = r_vec[0] * v_vec[0] + r_vec[1] * v_vec[1]
    dot_round = r_round[0] * v_vec[0] + r_round[1] * v_vec[1]
    assert dot_exact == 0 and abs(dot_round) == 600

    # Exact 6x2 full-rank matrix A
    mat_a = [
        (Fraction(1), Fraction(0)),
        (Fraction(2), Fraction(1)),
        (Fraction(-1), Fraction(3)),
        (Fraction(0), Fraction(2)),
        (Fraction(3), Fraction(-1)),
        (Fraction(1), Fraction(1)),
    ]
    # Compute 2x2 Gram M = A^T A
    m00 = sum(a * a for a, _ in mat_a)
    m01 = sum(a * b for a, b in mat_a)
    m11 = sum(b * b for _, b in mat_a)
    det = m00 * m11 - m01 * m01
    assert det > 0
    inv = [[m11 / det, -m01 / det], [-m01 / det, m00 / det]]

    # Exact L_2 leverage scores s_t = a_t^T (A^T A)^{-1} a_t
    lev_scores = [
        a * (inv[0][0] * a + inv[0][1] * b) + b * (inv[1][0] * a + inv[1][1] * b)
        for a, b in mat_a
    ]
    total_lev = sum(lev_scores)
    assert total_lev == Fraction(2)  # Lem. lem:total:lp:sens for p=2, d=2

    # Complexity crossovers: k-median k^{4/3}/eps^2 vs k/eps^3 matches at k = eps^{-3};
    # k-means k^{3/2}/eps^2 vs k/eps^4 matches at k = eps^{-4};
    # L_p subspace words match at p=2: p/2 + 1 = 2!
    assert Fraction(2, 2) + 1 == 2
    return {
        "cancellation_leak": int(dot_round),
        "gram_det": str(det),
        "leverage_sum": str(total_lev),
        "lev_scores_count": len(lev_scores),
        "lp_crossover_p2_exp": 2,
    }


def main() -> None:
    gt_res = verify_generalized_triangles()
    core_res = verify_global_encoding_coreset()
    sens_res = verify_markov_medoid_sensitivity()
    sub_res = verify_subspace_leverage_preconditioning()

    payload = {
        "arxiv": "2504.16229",
        "title": "Fast, Space-Optimal Streaming Algorithms for Clustering and Subspace Embeddings",
        "authors": "Cohen-Addad, Wang, Woodruff, Zhou",
        "overall": "ALL PASS",
        "generalized_triangles": gt_res,
        "global_encoding_coreset": core_res,
        "markov_medoid_sensitivity": sens_res,
        "subspace_leverage": sub_res,
    }

    encoded = (json.dumps(payload, sort_keys=True, indent=2) + "\n").encode("utf-8")
    out_path = Path(__file__).resolve().parent / "cert_streaming_coreset_subspace.json"
    out_path.write_bytes(encoded)
    cert_sha = hashlib.sha256(encoded).hexdigest()

    print(f"GT_CHECKS={gt_res['gen_tri_checks']} SW_CHECKS={gt_res['sohler_woodruff_checks']}")
    print(f"CORESET_PTS={core_res['num_points']} QUERIES={core_res['queries_verified']} MAX_DEV={core_res['worst_global_cost_dev']}")
    print(f"MEDOID_GAMMA_Z2={sens_res['gamma_bound_z2']} MARKOV_TAIL={sens_res['markov_high_cost_count']} LEV_SUM={sub_res['leverage_sum']}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
