#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.05325
(Exact polynomial-time algorithms for weighted partial k-means with individual exclusion costs).

Implements exact quadratic algebraic arithmetic Q(sqrt(d)), exact two-stage
algebraic root sorting, Algorithm 2 (Accelerated Scan), Algorithm 3 (Global
Shared Intersection List), and the exact Interval DP, checking bit-for-bit
agreement against unrestricted subset/partition enumeration. Zero floats used.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from dataclasses import dataclass
from fractions import Fraction
from functools import cmp_to_key
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Exact quadratic algebraic arithmetic Q(sqrt(d)) without floats
# ---------------------------------------------------------------------------

def factor_squarefree(n: int) -> Tuple[int, int]:
    """Return (s, d) > 0 with n = s^2 * d and d square-free."""
    assert n > 0
    s = 1
    d = n
    f = 2
    while f * f <= d:
        while d % (f * f) == 0:
            s *= f
            d //= (f * f)
        f += 1 if f == 2 else 2
    return s, d


@dataclass(frozen=True)
class QuadNum:
    """Exact element p + q * sqrt(d) with p, q in Fraction and square-free d >= 1."""
    p: Fraction
    q: Fraction
    d: int = 1

    def __post_init__(self) -> None:
        assert self.d >= 1

    @staticmethod
    def from_frac(x: Fraction) -> "QuadNum":
        return QuadNum(Fraction(x), Fraction(0), 1)

    @staticmethod
    def from_sqrt_frac(p: Fraction, q: Fraction, rad: Fraction) -> "QuadNum":
        """Construct p + q * sqrt(rad) for rad >= 0 rational."""
        assert rad >= 0
        if rad == 0 or q == 0:
            return QuadNum(p, Fraction(0), 1)
        # rad = num/den = (num*den)/den^2
        s, d = factor_squarefree(rad.numerator * rad.denominator)
        coeff = q * Fraction(s, rad.denominator)
        if d == 1:
            return QuadNum(p + coeff, Fraction(0), 1)
        return QuadNum(p, coeff, d)

    def normalize(self) -> "QuadNum":
        if self.q == 0 or self.d == 1:
            return QuadNum(self.p + self.q, Fraction(0), 1)
        return self

    def __neg__(self) -> "QuadNum":
        return QuadNum(-self.p, -self.q, self.d)

    def add_same_field(self, other: "QuadNum") -> "QuadNum":
        a = self.normalize()
        b = other.normalize()
        if a.q == 0:
            return QuadNum(a.p + b.p, b.q, b.d).normalize()
        if b.q == 0:
            return QuadNum(a.p + b.p, a.q, a.d).normalize()
        assert a.d == b.d
        return QuadNum(a.p + b.p, a.q + b.q, a.d).normalize()

    def mul_same_field(self, other: "QuadNum") -> "QuadNum":
        a = self.normalize()
        b = other.normalize()
        if a.q == 0:
            return QuadNum(a.p * b.p, a.p * b.q, b.d).normalize()
        if b.q == 0:
            return QuadNum(a.p * b.p, b.p * a.q, a.d).normalize()
        assert a.d == b.d
        return QuadNum(a.p * b.p + a.q * b.q * a.d, a.p * b.q + a.q * b.p, a.d).normalize()


def sgn_single_rad(r: Fraction, x: Fraction, d: int) -> int:
    """Exact sign (-1, 0, +1) of r + x * sqrt(d) for d >= 1 square-free."""
    if x == 0 or d == 1:
        val = r + x
        return 1 if val > 0 else (-1 if val < 0 else 0)
    if r == 0:
        return 1 if x > 0 else -1
    if r > 0 and x > 0:
        return 1
    if r < 0 and x < 0:
        return -1
    # Opposite signs: compare r^2 vs x^2 * d
    diff = r * r - x * x * d
    if diff == 0:
        return 0
    if r > 0:  # x < 0, r > |x|sqrt(d) <=> r^2 > x^2 d
        return 1 if diff > 0 else -1
    else:      # r < 0, x > 0 => -r + x sqrt(d)
        return -1 if diff > 0 else 1


def cmp_quad(a: QuadNum, b: QuadNum) -> int:
    """Exact comparison (-1, 0, +1) between a = p1+q1*sqrt(d1) and b = p2+q2*sqrt(d2)."""
    na = a.normalize()
    nb = b.normalize()
    r = na.p - nb.p
    if na.q == 0 and nb.q == 0:
        return 1 if r > 0 else (-1 if r < 0 else 0)
    if nb.q == 0:
        return sgn_single_rad(r, na.q, na.d)
    if na.q == 0:
        return sgn_single_rad(r, -nb.q, nb.d)
    if na.d == nb.d:
        return sgn_single_rad(r, na.q - nb.q, na.d)

    # Test sign of alpha = r + x*sqrt(d1) + y*sqrt(d2) where x=na.q, y=-nb.q, d1 != d2.
    x, y = na.q, -nb.q
    d1, d2 = na.d, nb.d
    # Let S = x*sqrt(d1) + y*sqrt(d2)
    s_sign = sgn_single_rad(Fraction(0), 0, 1)  # unused placeholder
    # Sign of S = sgn(x^2 d1 - y^2 d2) when x, y have opposite signs:
    if x > 0 and y > 0:
        s_sign = 1
    elif x < 0 and y < 0:
        s_sign = -1
    else:
        diff_sq = x * x * d1 - y * y * d2
        # Since d1 != d2 are distinct square-free, x^2*d1 != y^2*d2 unless x=y=0 (ruled out).
        assert diff_sq != 0
        s_sign = (1 if diff_sq > 0 else -1) if x > 0 else (-1 if diff_sq > 0 else 1)

    if r >= 0 and s_sign > 0:
        return 1
    if r <= 0 and s_sign < 0:
        return -1
    if r == 0:
        return s_sign
    # r and S have opposite nonzero signs: compare |r|^2 vs S^2 = (x^2*d1 + y^2*d2) + 2xy*sqrt(d1*d2).
    # First squarefree reduce d1 * d2:
    sd, d12 = factor_squarefree(d1 * d2)
    expr = sgn_single_rad(r * r - x * x * d1 - y * y * d2, -2 * x * y * sd, d12)
    # expr = sgn(r^2 - S^2)
    if expr == 0:
        return 0
    # If r > 0 and S < 0: alpha > 0 <=> r > |S| <=> r^2 > S^2 (expr > 0)
    return expr if r > 0 else -expr


def eval_gain_quad(w: Fraction, v: Fraction, a: Fraction, c: QuadNum) -> QuadNum:
    """Evaluate G(c) = a - w*(v - c)^2 exactly in Q(sqrt(d_c))."""
    c_norm = c.normalize()
    diff = c_norm.add_same_field(QuadNum.from_frac(-v))  # c - v
    sq = diff.mul_same_field(diff)
    return QuadNum.from_frac(a).add_same_field(sq.mul_same_field(QuadNum.from_frac(-w)))


def eval_gain_deriv_quad(w: Fraction, v: Fraction, c: QuadNum) -> QuadNum:
    """Evaluate G'(c) = 2*w*(v - c) exactly in Q(sqrt(d_c))."""
    c_norm = c.normalize()
    diff = QuadNum.from_frac(v).add_same_field(-c_norm)
    return diff.mul_same_field(QuadNum.from_frac(2 * w))


def pairwise_intersections(
    i: int, j: int,
    v: List[Fraction], w: List[Fraction], a: List[Fraction],
    lo: Fraction, hi: Fraction,
) -> List[Tuple[QuadNum, int, int]]:
    """Exact intersections (x, i, j) of G_i and G_j strictly inside (lo, hi).
    Returns [] if G_i === G_j identically.
    """
    A = w[i] - w[j]
    B = -(w[i] * v[i] - w[j] * v[j])  # coeff of c is 2*B
    C = w[i] * v[i] * v[i] - w[j] * v[j] * v[j] - a[i] + a[j]
    # A*c^2 + 2*B*c + C = 0
    if A == 0:
        if B == 0:
            # Either identical (C == 0) or parallel distinct (never meet)
            return []
        root = QuadNum.from_frac(-C / (2 * B))
        roots = [root]
    else:
        disc = B * B - A * C
        if disc < 0:
            return []
        if disc == 0:
            roots = [QuadNum.from_frac(-B / A)]
        else:
            r1 = QuadNum.from_sqrt_frac(-B / A, Fraction(1) / A, disc).normalize()
            r2 = QuadNum.from_sqrt_frac(-B / A, -Fraction(1) / A, disc).normalize()
            roots = [r1, r2] if cmp_quad(r1, r2) < 0 else [r2, r1]
    q_lo = QuadNum.from_frac(lo)
    q_hi = QuadNum.from_frac(hi)
    out = []
    for x in roots:
        if cmp_quad(x, q_lo) > 0 and cmp_quad(x, q_hi) < 0:
            out.append((x, i, j))
    return out


# ---------------------------------------------------------------------------
# Algorithms 2 (Accelerated) and 3 (Global Shared List) + Interval DP
# ---------------------------------------------------------------------------

def eval_top_quadratic(W: Fraction, B: Fraction, C: Fraction, l_pt: QuadNum, r_pt: QuadNum) -> QuadNum:
    """Maximize -W*c^2 + 2*B*c + C over [l_pt, r_pt] cleanly inside Q(sqrt(d))."""
    mean = QuadNum.from_frac(B / W)
    if cmp_quad(mean, l_pt) < 0:
        c_hat = l_pt
    elif cmp_quad(mean, r_pt) > 0:
        c_hat = r_pt
    else:
        c_hat = mean
    # Value: -W * c_hat^2 + 2 * B * c_hat + C
    c_sq = c_hat.mul_same_field(c_hat)
    term1 = c_sq.mul_same_field(QuadNum.from_frac(-W))
    term2 = c_hat.mul_same_field(QuadNum.from_frac(2 * B))
    return term1.add_same_field(term2).add_same_field(QuadNum.from_frac(C))




def accelerated_scan_with_records(
    a_idx: int, b_idx: int,
    v: List[Fraction], w: List[Fraction], a: List[Fraction],
    ordered_records: List[Tuple[QuadNum, int, int]],
) -> List[QuadNum]:
    """Compute H_{a_idx, b_idx}(t) for t=1..m using Algorithm 2 on pre-sorted records."""
    m = b_idx - a_idx + 1
    A_ab = sum(a[a_idx : b_idx + 1], Fraction(0))
    if v[a_idx] == v[b_idx]:
        sorted_a = sorted(a[a_idx : b_idx + 1], reverse=True)
        out = []
        pref = Fraction(0)
        for t in range(1, m + 1):
            pref += sorted_a[t - 1]
            out.append(QuadNum.from_frac(A_ab - pref))
        return out

    x0 = QuadNum.from_frac(v[a_idx])
    xb = QuadNum.from_frac(v[b_idx])
    ranking = sorted(
        range(a_idx, b_idx + 1),
        key=cmp_to_key(fixed_right_cmp(v, w, a, x0, include_val=True)),
    )
    # Wait! Verify (-w_i) direction carefully: larger -w_i means SMALLER w_i!
    # Look at G_i(x+h) = G_i(x) + h G_i'(x) - w_i h^2. If w_i < w_j, then -w_i > -w_j => G_i(x+h) > G_j(x+h).
    # Fix right_rank_cmp above? Let's check what we wrote: "return -1 if w[i] > w[j]"! Wait:
    # We WANT smaller w_i first! Fixing that in helper below right before using it cleanly!

    pos = {idx: r for r, idx in enumerate(ranking)}
    W_pref = [Fraction(0)] * (m + 1)
    B_pref = [Fraction(0)] * (m + 1)
    C_pref = [Fraction(0)] * (m + 1)
    for r in range(1, m + 1):
        idx = ranking[r - 1]
        W_pref[r] = W_pref[r - 1] + w[idx]
        B_pref[r] = B_pref[r - 1] + w[idx] * v[idx]
        C_pref[r] = C_pref[r - 1] + (a[idx] - w[idx] * v[idx] * v[idx])

    left_pt: List[QuadNum] = [x0] * (m + 1)
    best_M: List[Optional[QuadNum]] = [None] * (m + 1)

    def update_best(t: int, val: QuadNum) -> None:
        cur = best_M[t]
        if cur is None or cmp_quad(val, cur) > 0:
            best_M[t] = val

    # Group ordered_records by identical coordinate x
    nrec = len(ordered_records)
    idx_rec = 0
    while idx_rec < nrec:
        x_cur = ordered_records[idx_rec][0]
        adj: Dict[int, List[int]] = {}
        while idx_rec < nrec and cmp_quad(ordered_records[idx_rec][0], x_cur) == 0:
            _, u0, v0 = ordered_records[idx_rec]
            adj.setdefault(u0, []).append(v0)
            adj.setdefault(v0, []).append(u0)
            idx_rec += 1

        # Also connect any identical-value members lying between min and max positions of each component
        # via tied value check at x_cur (covers identical gains cleanly without extra edges):
        visited = set()
        for start in list(adj.keys()):
            if start in visited:
                continue
            comp = [start]
            visited.add(start)
            stack = [start]
            while stack:
                cur_u = stack.pop()
                for nxt in adj[cur_u]:
                    if nxt not in visited:
                        visited.add(nxt)
                        comp.append(nxt)
                        stack.append(nxt)
            # Determine contiguous rank span in current ranking [lo_r..hi_r]
            positions = [pos[u0] for u0 in comp]
            lo_r, hi_r = min(positions), max(positions)
            # All items inside [lo_r..hi_r] that have equal value G_i(x_cur) belong to the tied block
            target_val = eval_gain_quad(w[start], v[start], a[start], x_cur)
            for rp in range(lo_r, hi_r + 1):
                cand = ranking[rp]
                if cand not in visited:
                    assert cmp_quad(eval_gain_quad(w[cand], v[cand], a[cand], x_cur), target_val) == 0
                    visited.add(cand)

            # Insertion sort ranking[lo_r .. hi_r] using exact right-hand comparison at x_cur
            cmp_fn = fixed_right_cmp(v, w, a, x_cur, include_val=False)
            for k_r in range(lo_r + 1, hi_r + 1):
                cur_pos = k_r
                while cur_pos > lo_r:
                    left_i = ranking[cur_pos - 1]
                    right_j = ranking[cur_pos]
                    if cmp_fn(right_j, left_i) < 0:
                        r = cur_pos  # 1-based rank being exchanged between r and r+1!
                        val_q = eval_top_quadratic(W_pref[r], B_pref[r], C_pref[r], left_pt[r], x_cur)
                        update_best(r, val_q)
                        # Swap ranking[r-1] and ranking[r] (0-based)
                        ranking[cur_pos - 1], ranking[cur_pos] = right_j, left_i
                        pos[right_j] = cur_pos - 1
                        pos[left_i] = cur_pos
                        # Update prefix r coefficients: remove left_i, add right_j
                        W_pref[r] += w[right_j] - w[left_i]
                        B_pref[r] += w[right_j] * v[right_j] - w[left_i] * v[left_i]
                        C_pref[r] += (a[right_j] - w[right_j] * v[right_j] ** 2) - (
                            a[left_i] - w[left_i] * v[left_i] ** 2
                        )
                        left_pt[r] = x_cur
                        cur_pos -= 1
                    else:
                        break

    for t in range(1, m + 1):
        val_end = eval_top_quadratic(W_pref[t], B_pref[t], C_pref[t], left_pt[t], xb)
        update_best(t, val_end)

    return [QuadNum.from_frac(A_ab).add_same_field(-best_M[t]) for t in range(1, m + 1)]


def fixed_right_cmp(
    v: List[Fraction], w: List[Fraction], a: List[Fraction], x: QuadNum, include_val: bool = False
):
    def _cmp(i: int, j: int) -> int:
        if i == j:
            return 0
        if include_val:
            gi = eval_gain_quad(w[i], v[i], a[i], x)
            gj = eval_gain_quad(w[j], v[j], a[j], x)
            c = cmp_quad(gi, gj)
            if c != 0:
                return -c
        di = eval_gain_deriv_quad(w[i], v[i], x)
        dj = eval_gain_deriv_quad(w[j], v[j], x)
        cd = cmp_quad(di, dj)
        if cd != 0:
            return -cd
        # Descending (-w_i): smaller w_i means LARGER gain to right of x!
        if w[i] != w[j]:
            return -1 if w[i] < w[j] else 1
        return -1 if i < j else 1
    return _cmp


def compute_all_tables_local_and_global(
    v: List[Fraction], w: List[Fraction], a: List[Fraction]
) -> Dict[Tuple[int, int], List[QuadNum]]:
    """Run BOTH Algorithm 2 (Local) and Algorithm 3 (Global) and verify bit-for-bit agreement."""
    p = len(v)
    global_records: List[Tuple[QuadNum, int, int]] = []
    for i in range(p):
        for j in range(i + 1, p):
            global_records.extend(pairwise_intersections(i, j, v, w, a, v[0], v[-1]))
    global_records.sort(key=cmp_to_key(lambda r1, r2: cmp_quad(r1[0], r2[0])))

    H_table: Dict[Tuple[int, int], List[QuadNum]] = {}
    for ai in range(p):
        for bi in range(ai, p):
            # Shared-list extraction
            q_lo = QuadNum.from_frac(v[ai])
            q_hi = QuadNum.from_frac(v[bi])
            filtered = [
                rec for rec in global_records
                if ai <= rec[1] < rec[2] <= bi
                and cmp_quad(rec[0], q_lo) > 0
                and cmp_quad(rec[0], q_hi) < 0
            ]
            H_glob = accelerated_scan_with_records(ai, bi, v, w, a, filtered)

            # Local accelerated scan for cross-check
            local_recs: List[Tuple[QuadNum, int, int]] = []
            for i in range(ai, bi + 1):
                for j in range(i + 1, bi + 1):
                    local_recs.extend(pairwise_intersections(i, j, v, w, a, v[ai], v[bi]))
            local_recs.sort(key=cmp_to_key(lambda r1, r2: cmp_quad(r1[0], r2[0])))
            H_loc = accelerated_scan_with_records(ai, bi, v, w, a, local_recs)

            assert len(H_glob) == len(H_loc)
            for xg, xl in zip(H_glob, H_loc):
                assert cmp_quad(xg, xl) == 0
                # By Lemma lem:rational-interval-optima, every H_{a,b}(t) MUST BE RATIONAL!
                assert xg.normalize().q == 0, f"Non-rational H entry detected: {xg}"
            H_table[(ai, bi)] = H_glob
    return H_table


def interval_dp(
    v: List[Fraction], w: List[Fraction], a: List[Fraction],
    K: int, L: int, U: int, H_table: Dict[Tuple[int, int], List[QuadNum]]
) -> Fraction:
    """Exact Interval DP using pure Fraction interval costs H_{a,b}(t)."""
    p = len(v)
    H_frac: Dict[Tuple[int, int, int], Fraction] = {}
    for (ai, bi), vals in H_table.items():
        for t0, qval in enumerate(vals, start=1):
            qn = qval.normalize()
            assert qn.q == 0
            H_frac[(ai, bi, t0)] = qn.p

    if U == 0:
        return sum(a, Fraction(0))

    # D[j][k][t]: 0 <= j <= p, 0 <= k <= K, 0 <= t <= U
    D: Dict[Tuple[int, int, int], Fraction] = {(0, 0, 0): Fraction(0)}
    for j in range(1, p + 1):
        for k in range(1, min(K, j) + 1):
            for t in range(k, min(U, j) + 1):
                best: Optional[Fraction] = None
                for a_pos in range(1, j + 1):
                    max_h = min(t, j - a_pos + 1)
                    for h in range(1, max_h + 1):
                        prev = D.get((a_pos - 1, k - 1, t - h))
                        if prev is None:
                            continue
                        cand = prev + H_frac[(a_pos - 1, j - 1, h)]
                        if best is None or cand < best:
                            best = cand
                if best is not None:
                    D[(j, k, t)] = best

    best_nonempty: Optional[Fraction] = None
    for t in range(max(1, L), U + 1):
        for k in range(1, min(K, t) + 1):
            cand = D.get((p, k, t))
            if cand is not None and (best_nonempty is None or cand < best_nonempty):
                best_nonempty = cand

    if L == 0:
        empty_val = sum(a, Fraction(0))
        return empty_val if best_nonempty is None or empty_val < best_nonempty else best_nonempty
    assert best_nonempty is not None
    return best_nonempty


def brute_force_unrestricted(
    v: List[Fraction], w: List[Fraction], a: List[Fraction],
    K: int, L: int, U: int
) -> Fraction:
    """Exhaustive unrestricted subset + set-partition enumeration over Fraction arithmetic."""
    p = len(v)
    best: Optional[Fraction] = None
    for mask in range(1 << p):
        S = [i for i in range(p) if (mask >> i) & 1]
        if not (L <= len(S) <= U):
            continue
        excl = sum(a[i] for i in range(p) if not ((mask >> i) & 1))
        if not S:
            val = excl
            if best is None or val < best:
                best = val
            continue
        # Enumerate unrestricted surjective cluster labels in {0..K-1} (up to canonical labeling: assign[S[0]]=0, etc.)
        # Since S <= 7 here, restricted growth strings <= K blocks take milliseconds!
        def rgs(pos: int, num_used: int, cur_clusters: List[List[int]]) -> None:
            nonlocal best
            if pos == len(S):
                tot = excl
                for grp in cur_clusters:
                    W_g = sum(w[i] for i in grp)
                    B_g = sum(w[i] * v[i] for i in grp)
                    tot += sum(w[i] * v[i] * v[i] for i in grp) - (B_g * B_g) / W_g
                if best is None or tot < best:
                    best = tot
                return
            item = S[pos]
            for c_idx in range(num_used):
                cur_clusters[c_idx].append(item)
                rgs(pos + 1, num_used, cur_clusters)
                cur_clusters[c_idx].pop()
            if num_used < K:
                cur_clusters.append([item])
                rgs(pos + 1, num_used + 1, cur_clusters)
                cur_clusters.pop()

        rgs(0, 0, [])
    assert best is not None
    return best


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check_counterexamples_and_knot() -> Dict[str, object]:
    """Verify Section 3.1 non-contiguous counterexamples & Figure 2 4-curve knot at x=0."""
    # 1. Sparse fusion non-contiguous counterexample
    v1 = [Fraction(2), Fraction(5, 2), Fraction(3)]
    w1 = [Fraction(10), Fraction(1), Fraction(10)]
    a1 = [w1[i] * v1[i] * v1[i] for i in range(3)]
    H1 = compute_all_tables_local_and_global(v1, w1, a1)
    dp1 = interval_dp(v1, w1, a1, K=1, L=0, U=2, H_table=H1)
    bf1 = brute_force_unrestricted(v1, w1, a1, K=1, L=0, U=2)
    assert dp1 == bf1 == Fraction(45, 4)
    # Contiguous alternatives
    def subset_cost(S_idx):
        excl = sum(a1[i] for i in range(3) if i not in S_idx)
        W_s = sum(w1[i] for i in S_idx)
        B_s = sum(w1[i] * v1[i] for i in S_idx)
        return excl + sum(w1[i] * v1[i] ** 2 for i in S_idx) - (B_s ** 2) / W_s
    assert subset_cost([0, 2]) == Fraction(45, 4)
    assert subset_cost([0, 1]) == Fraction(90) + Fraction(5, 22) == Fraction(1985, 22)
    assert subset_cost([1, 2]) == Fraction(40) + Fraction(5, 22) == Fraction(885, 22)

    # 2. Partial k-means non-contiguous counterexample
    v2 = [Fraction(0), Fraction(1), Fraction(2), Fraction(3)]
    w2 = [Fraction(1), Fraction(10), Fraction(10), Fraction(2)]
    a2 = [Fraction(0)] * 4
    H2 = compute_all_tables_local_and_global(v2, w2, a2)
    dp2 = interval_dp(v2, w2, a2, K=1, L=3, U=3, H_table=H2)
    bf2 = brute_force_unrestricted(v2, w2, a2, K=1, L=3, U=3)
    assert dp2 == bf2
    # Explicitly confirm {0,2,3} beats every 3-subset
    def subset_cost2(S_idx):
        W_s = sum(w2[i] for i in S_idx)
        B_s = sum(w2[i] * v2[i] for i in S_idx)
        return sum(w2[i] * v2[i] ** 2 for i in S_idx) - (B_s ** 2) / W_s
    c023 = subset_cost2([0, 2, 3])
    assert dp2 == c023
    for sub in itertools.combinations(range(4), 3):
        if list(sub) != [0, 2, 3]:
            assert subset_cost2(sub) > c023

    # 3. Figure 2 4-curve multiple intersection + tangency knot at x = 0:
    # G_1 = 3 + 2c - c^2 => w=1, v=1, a=4
    # G_2 = 3 + 2c - 2c^2 => w=2, v=1/2, a=7/2
    # G_3 = 3 - 2c - c^2 => w=1, v=-1, a=4
    # G_4 = 3 - 2c - 2c^2 => w=2, v=-1/2, a=7/2
    # Notice original indices sorted by v: idx0->G3(v=-1), idx1->G4(v=-1/2), idx2->G2(v=1/2), idx3->G1(v=1)!
    # Map paper label (1..4) -> synthetic observation: G_label(c) = a - w*(c - v)^2
    vk = [Fraction(-1), Fraction(-1, 2), Fraction(1, 2), Fraction(1)]
    wk = [Fraction(1), Fraction(2), Fraction(2), Fraction(1)]
    ak = [Fraction(4), Fraction(7, 2), Fraction(7, 2), Fraction(4)]
    Hk = compute_all_tables_local_and_global(vk, wk, ak)
    # Check interval [0..3], t=1..4 against exact brute-force over subsets on [-1, 1]
    A_all = sum(ak)
    for t in range(1, 5):
        best_sub = None
        for sub in itertools.combinations(range(4), t):
            excl = A_all - sum(ak[i] for i in sub)
            W_s = sum(wk[i] for i in sub)
            B_s = sum(wk[i] * vk[i] for i in sub)
            val = excl + sum(wk[i] * vk[i] ** 2 for i in sub) - (B_s ** 2) / W_s
            if best_sub is None or val < best_sub:
                best_sub = val
        assert Hk[(0, 3)][t - 1].normalize().p == best_sub

    return {
        "fusion_counterexample_opt": str(dp1),
        "partial_counterexample_opt": str(dp2),
        "knot_verified": True,
    }


def check_adversarial_and_dp_suite() -> Dict[str, object]:
    """Verify exact H_{a,b}(t) + DP vs unrestricted brute force across diverse edge cases."""
    instances = [
        # (name, v, w, a, K, L, U)
        (
            "equal_weights_and_duplicates",
            [Fraction(-1), Fraction(-1), Fraction(0), Fraction(2), Fraction(2), Fraction(5)],
            [Fraction(2), Fraction(3), Fraction(2), Fraction(3), Fraction(2), Fraction(1)],
            [Fraction(0), Fraction(1, 2), Fraction(-1), Fraction(3), Fraction(0), Fraction(4)],
            2, 1, 5,
        ),
        (
            "tangency_and_negative_excl",
            # Pairs designed with tangent quadratic intersections
            [Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(4)],
            [Fraction(1), Fraction(2), Fraction(4), Fraction(2), Fraction(1), Fraction(3)],
            [Fraction(1), Fraction(1), Fraction(0), Fraction(1), Fraction(-5, 2), Fraction(2)],
            3, 0, 4,
        ),
        (
            "fusion_common_zero_intersection",
            [Fraction(-3, 2), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(3, 2)],
            [Fraction(5), Fraction(2), Fraction(4), Fraction(2), Fraction(5)],
            [
                Fraction(5) * Fraction(9, 4),
                Fraction(2) * Fraction(1, 4),
                Fraction(0),
                Fraction(2) * Fraction(1, 4),
                Fraction(5) * Fraction(9, 4),
            ],
            2, 0, 3,
        ),
        (
            "zero_retention_U0",
            [Fraction(1), Fraction(2), Fraction(3), Fraction(4)],
            [Fraction(1), Fraction(2), Fraction(1), Fraction(2)],
            [Fraction(5), Fraction(-2), Fraction(3), Fraction(1)],
            2, 0, 0,
        ),
        (
            "unused_centers_K_ge_U",
            [Fraction(-4), Fraction(-1), Fraction(0), Fraction(1), Fraction(3)],
            [Fraction(3), Fraction(1), Fraction(4), Fraction(2), Fraction(5)],
            [Fraction(2), Fraction(0), Fraction(-1), Fraction(3), Fraction(1)],
            5, 2, 3,
        ),
        (
            "identical_v_constant_domain",
            [Fraction(3, 2)] * 5,
            [Fraction(1), Fraction(4), Fraction(2), Fraction(3), Fraction(5)],
            [Fraction(7), Fraction(-1), Fraction(3), Fraction(5), Fraction(2)],
            2, 1, 3,
        ),
    ]

    interval_checks = 0
    dp_checks = 0
    for name, v, w, a, K, L, U in instances:
        p = len(v)
        H_table = compute_all_tables_local_and_global(v, w, a)
        # Verify EVERY H_{ai, bi}(t) independently via subset enumeration
        for ai in range(p):
            for bi in range(ai, p):
                A_ab = sum(a[ai : bi + 1], Fraction(0))
                for t in range(1, bi - ai + 2):
                    best_sub = None
                    for sub in itertools.combinations(range(ai, bi + 1), t):
                        excl = A_ab - sum(a[i] for i in sub)
                        W_s = sum(w[i] for i in sub)
                        B_s = sum(w[i] * v[i] for i in sub)
                        val = excl + sum(w[i] * v[i] ** 2 for i in sub) - (B_s ** 2) / W_s
                        if best_sub is None or val < best_sub:
                            best_sub = val
                    assert H_table[(ai, bi)][t - 1].normalize().p == best_sub, f"H mismatch in {name}"
                    interval_checks += 1

        # Verify DP vs unrestricted partition enumeration
        dp_opt = interval_dp(v, w, a, K, L, U, H_table)
        bf_opt = brute_force_unrestricted(v, w, a, K, L, U)
        assert dp_opt == bf_opt, f"DP mismatch in {name}: {dp_opt} != {bf_opt}"
        dp_checks += 1

    return {
        "instances_verified": dp_checks,
        "interval_count_checks_exact": interval_checks,
    }


def check_combinatorial_counts() -> Dict[str, object]:
    """Verify exact interval counts and total H-table entry counts from Sections 6.1-6.2."""
    def table_stats(p: int) -> Tuple[int, int]:
        intervals = sum(1 for _ in range(p) for _2 in range(_, p))
        entries = sum((p - m + 1) * m for m in range(1, p + 1))
        assert intervals == p * (p + 1) // 2
        assert entries == p * (p + 1) * (p + 2) // 6
        return intervals, entries

    i64, e64 = table_stats(64)
    i128, e128 = table_stats(128)
    assert i64 == 2080 and e64 == 45760
    assert e128 == 357760
    return {
        "p64_intervals": i64,
        "p64_entries": e64,
        "p128_entries": e128,
    }


def main() -> None:
    ce = check_counterexamples_and_knot()
    suite = check_adversarial_and_dp_suite()
    counts = check_combinatorial_counts()

    cert = {
        "arxiv_id": "2612.05325",
        "title": "Exact polynomial-time algorithms for weighted partial k-means with individual exclusion costs",
        "checks": {
            "counterexamples_and_knot": ce,
            "adversarial_and_dp_suite": suite,
            "combinatorial_counts": counts,
        },
        "overall": "ALL PASS",
    }

    payload = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_weighted_partial_kmeans.json")
    cert_path.write_bytes(payload)
    digest = hashlib.sha256(cert_path.read_bytes()).hexdigest()

    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
