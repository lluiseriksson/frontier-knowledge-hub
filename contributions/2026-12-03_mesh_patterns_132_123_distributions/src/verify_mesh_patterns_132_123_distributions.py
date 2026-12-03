r"""
Exact zero-float verifier for Galehenbek, Gao, Kitaev, Li, Li & Zhanseitov
(arXiv:2612.02532), "Distributions of mesh patterns of short lengths on
132-avoiding permutations"
— Full SOS-DP Exhaustive Audit of all 1,024 length-2 mesh patterns on Av_n(132)
  for n = 0..7 (2 levels past paper's n=5), Complete Table 1 (52 tree-involution
  pairs), Table 2 (11 bivariate GFs), Corollary 5.2 (exact 48 same-shading codes),
  Corollary 5.4 (4 Wilf GFs), Lemma 4.7 uniform recurrence (65,536 checks),
  AND Question #3 exact Av_n(123) forced-empty & n=0..7 distribution/Wilf census.

Pure Python stdlib, 0 floats, deterministic SHA-256 certificate.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Generators for Av_n(132) and Av_n(123)
# ---------------------------------------------------------------------------

def gen_av132(n: int) -> List[Tuple[int, ...]]:
    """Generate Av_n(132) via unique decomposition pi = (alpha + b) n beta."""
    memo: Dict[int, List[Tuple[int, ...]]] = {0: [()]}
    for m in range(1, n + 1):
        res: List[Tuple[int, ...]] = []
        for a in range(m):
            b = m - 1 - a
            for alpha in memo[a]:
                shifted = tuple(x + b for x in alpha)
                for beta in memo[b]:
                    res.append(shifted + (m,) + beta)
        memo[m] = res
    return memo[n]


def gen_av123(n: int) -> List[Tuple[int, ...]]:
    """Generate Av_n(123) via right-to-left or backtrack with decreasing-lmin invariant."""
    # Backtrack: a partial prefix avoids 123 iff no new element exceeds an element
    # that already has a smaller element to its left. Track min_val and min_after_inc!
    res: List[Tuple[int, ...]] = []
    used = [False] * (n + 1)
    cur: List[int] = []

    def bt(pos: int, min1: int, min2: int) -> None:
        # min1 = smallest value placed so far; min2 = smallest second element of an increasing pair so far
        if pos == n:
            res.append(tuple(cur))
            return
        for v in range(1, n + 1):
            if not used[v]:
                if v > min2:
                    continue  # would form (something < min2 < v) = 123!
                used[v] = True
                cur.append(v)
                nmin1 = v if v < min1 else min1
                nmin2 = v if (v > min1 and v < min2) else min2
                bt(pos + 1, nmin1, nmin2)
                cur.pop()
                used[v] = False

    bt(0, n + 1, n + 1)
    return res


# ---------------------------------------------------------------------------
# Fast 9-bit SOS-DP occurrence counter for ALL 1,024 length-2 mesh patterns
# Encoding from Sec. 4.3: cell (i, j) -> bit (3*i + j) in 0..8
# ---------------------------------------------------------------------------

def mesh_counts_all_1024(pi: Tuple[int, ...]) -> Tuple[List[int], List[int]]:
    """
    Returns (counts_12, counts_21), each of length 512, where counts_tau[m]
    is the exact number of occurrences of [tau; m] in pi.
    Uses exact 9-bit superset SOS DP: pair (idx1, idx2) with empty-cell mask E
    contributes +1 to every R subseteq E.
    """
    n = len(pi)
    c12 = [0] * 512
    c21 = [0] * 512
    for i in range(n):
        vi = pi[i]
        for j in range(i + 1, n):
            vj = pi[j]
            if vi < vj:
                lo, hi = vi, vj
                arr = c12
            else:
                lo, hi = vj, vi
                arr = c21
            occ = 0
            for k in range(n):
                if k == i or k == j:
                    continue
                vk = pi[k]
                ci = 0 if k < i else (1 if k < j else 2)
                cj = 0 if vk < lo else (1 if vk < hi else 2)
                occ |= 1 << (3 * ci + cj)
            empty_mask = 511 ^ occ
            arr[empty_mask] += 1

    # Superset SOS transform: c[R] = sum_{E supseteq R} raw[E]
    for bit in range(9):
        step = 1 << bit
        for mask in range(512):
            if not (mask & step):
                c12[mask] += c12[mask | step]
                c21[mask] += c21[mask | step]
    return c12, c21


def distribution_vectors(
    perms_by_n: List[List[Tuple[int, ...]]],
) -> Tuple[List[int], List[int], List[Tuple], List[Tuple], List[List[Dict[int, int]]]]:
    """
    Computes exact M_n (distribution) and Z_n (avoidance) distinct-class counts
    across all 1,024 length-2 mesh patterns for n = 0 .. len(perms_by_n)-1.
    Returns (M_counts, Z_counts, full_M_sigs, full_Z_sigs, poly_by_pat_n).
    """
    max_n = len(perms_by_n) - 1
    # poly[pat_id][n] = dict {occ_count: multiplicity}
    # pat_id in 0..511 is [12; m], 512..1023 is [21; m]
    polys: List[List[Dict[int, int]]] = [[{} for _ in range(max_n + 1)] for _ in range(1024)]
    for n, perms in enumerate(perms_by_n):
        for pi in perms:
            c12, c21 = mesh_counts_all_1024(pi)
            for m in range(512):
                v1 = c12[m]
                d1 = polys[m][n]
                d1[v1] = d1.get(v1, 0) + 1
                v2 = c21[m]
                d2 = polys[512 + m][n]
                d2[v2] = d2.get(v2, 0) + 1

    M_counts: List[int] = []
    Z_counts: List[int] = []
    sigs_M: List[Tuple] = [() for _ in range(1024)]
    sigs_Z: List[Tuple] = [() for _ in range(1024)]
    for n in range(max_n + 1):
        for pid in range(1024):
            item_M = tuple(sorted(polys[pid][n].items()))
            item_Z = polys[pid][n].get(0, 0)
            sigs_M[pid] = sigs_M[pid] + (item_M,)
            sigs_Z[pid] = sigs_Z[pid] + (item_Z,)
        M_counts.append(len(set(sigs_M)))
        Z_counts.append(len(set(sigs_Z)))
    return M_counts, Z_counts, sigs_M, sigs_Z, polys


# ---------------------------------------------------------------------------
# Tree involutions phi_0..phi_4 & Lemma 4.7 uniform recurrence on Av(132)
# ---------------------------------------------------------------------------

def decompose_132(pi: Tuple[int, ...]) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Decompose nonempty pi in Av_n(132) as (alpha + b) n beta -> (alpha, beta)."""
    n = len(pi)
    idx = pi.index(n)
    b = n - 1 - idx
    alpha = tuple(x - b for x in pi[:idx])
    beta = pi[idx + 1:]
    return alpha, beta


def phi0(pi: Tuple[int, ...]) -> Tuple[int, ...]:
    return pi


def phi2_mu(pi: Tuple[int, ...]) -> Tuple[int, ...]:
    if not pi:
        return ()
    n = len(pi)
    alpha, beta = decompose_132(pi)
    a = len(alpha)
    mb = phi2_mu(beta)
    ma = phi2_mu(alpha)
    return tuple(x + a for x in mb) + (n,) + ma


def phi1(pi: Tuple[int, ...]) -> Tuple[int, ...]:
    if len(pi) <= 1:
        return pi
    n = len(pi)
    alpha, beta = decompose_132(pi)
    a, b = len(alpha), len(beta)
    if a > 0 and b > 0:
        return tuple(x + b for x in phi1(alpha)) + (n,) + phi1(beta)
    if a > 0 and b == 0:
        return (n,) + phi1(alpha)
    return phi1(beta) + (n,)


def phi3(pi: Tuple[int, ...]) -> Tuple[int, ...]:
    if len(pi) <= 1:
        return pi
    n = len(pi)
    alpha, beta = decompose_132(pi)
    b = len(beta)
    return tuple(x + b for x in phi2_mu(alpha)) + (n,) + phi2_mu(beta)


def phi4(pi: Tuple[int, ...]) -> Tuple[int, ...]:
    if len(pi) <= 1:
        return pi
    n = len(pi)
    alpha, beta = decompose_132(pi)
    a = len(alpha)
    return tuple(x + a for x in beta) + (n,) + alpha


def count_len1_mesh(pi: Tuple[int, ...], mask4: int) -> int:
    """Count occurrences of length-1 mesh pattern (1, R) where bit (2*i + j) encodes (i,j) in {0,1}^2."""
    n = len(pi)
    cnt = 0
    for idx, v in enumerate(pi):
        occ = 0
        for k, u in enumerate(pi):
            if k == idx:
                continue
            ci = 0 if k < idx else 1
            cj = 0 if u < v else 1
            occ |= 1 << (2 * ci + cj)
        if (occ & mask4) == 0:
            cnt += 1
    return cnt


def check_lemma_4_7_uniform_recurrence(perms_132: List[List[Tuple[int, ...]]]) -> int:
    """Verify Lemma 4.7 Eq. (4.10) for ALL 1,024 patterns on all Av_n(132), 1 <= n <= 5."""
    # Precompute count_all for n=0..5
    cache: Dict[Tuple[int, ...], Tuple[List[int], List[int]]] = {}
    cache1: Dict[Tuple[Tuple[int, ...], int], int] = {}
    for n in range(6):
        for pi in perms_132[n]:
            cache[pi] = mesh_counts_all_1024(pi)
            for m4 in range(16):
                cache1[(pi, m4)] = count_len1_mesh(pi, m4)

    # Precompute R0, R1, R2 4-bit masks for each 9-bit mask m
    r0_mask = [0] * 512
    r1_mask = [0] * 512
    r2_mask = [0] * 512
    for m in range(512):
        m0 = m1 = m2 = 0
        for i in range(2):
            for j in range(2):
                if m & (1 << (3 * i + j)):
                    m0 |= 1 << (2 * i + j)
                if m & (1 << (3 * i + (j + 1))):
                    m1 |= 1 << (2 * i + j)
                if m & (1 << (3 * (i + 1) + j)):
                    m2 |= 1 << (2 * i + j)
        r0_mask[m], r1_mask[m], r2_mask[m] = m0, m1, m2

    checks = 0
    for n in range(1, 6):
        for pi in perms_132[n]:
            alpha, beta = decompose_132(pi)
            a_pos = 1 if len(alpha) > 0 else 0
            b_pos = 1 if len(beta) > 0 else 0
            c12, c21 = cache[pi]
            a12, a21 = cache[alpha]
            b12, b21 = cache[beta]
            for m in range(512):
                r01 = (m >> 1) & 1
                r02 = (m >> 2) & 1
                r12 = (m >> 5) & 1
                r20 = (m >> 6) & 1
                r22 = (m >> 8) & 1
                delta = 1 - r20 * b_pos
                u0a = cache1[(alpha, r0_mask[m])]
                u1a = cache1[(alpha, r1_mask[m])]
                u2b = cache1[(beta, r2_mask[m])]
                pred12 = delta * (1 - r22) * a12[m] + (1 - r02) * b12[m] + delta * u0a
                pred21 = delta * (1 - r22) * a21[m] + (1 - r02) * b21[m] + (1 - r01 * a_pos + (1 - r12) * u1a) * u2b
                assert c12[m] == pred12 and c21[m] == pred21
                checks += 2
    return checks


# ---------------------------------------------------------------------------
# Formal power series helpers (pure int/dict, zero floats) for Cor. 5.4 & Table 2
# ---------------------------------------------------------------------------

def poly_mul_trunc(A: List[int], B: List[int], deg: int) -> List[int]:
    out = [0] * (deg + 1)
    for i in range(min(len(A), deg + 1)):
        if A[i] == 0:
            continue
        for j in range(min(len(B), deg + 1 - i)):
            out[i + j] += A[i] * B[j]
    return out


def poly_inv_trunc(A: List[int], deg: int) -> List[int]:
    assert A[0] == 1
    inv = [0] * (deg + 1)
    inv[0] = 1
    for n in range(1, deg + 1):
        s = 0
        for k in range(1, min(len(A), n + 1)):
            s += A[k] * inv[n - k]
        inv[n] = -s
    return inv


def check_cor_5_4_wilf_gfs(polys_132: List[List[Dict[int, int]]], deg: int = 7) -> Dict[str, List[int]]:
    """
    Verify Corollary 5.4 (A_001, A_005, A_008, A_011) up to z^7 against direct
    counts [t^0] P_{p,n}(t) of Theorem 4.9 pairs (p4, p3, p2, p1).
    """
    # Catalan numbers C_0..C_deg
    C = [0] * (deg + 1)
    C[0] = 1
    for n in range(1, deg + 1):
        C[n] = sum(C[i] * C[n - 1 - i] for i in range(n))
    zC = [0] + C[:-1]
    one_m_z = [1, -1] + [0] * (deg - 1)
    inv_1mz = [1] * (deg + 1)

    # A_001 = 1 + z*C(z)
    A001 = [1] + C[:-1]
    # A_005 = (1 - z - z^2)*C(z) / (1 - z)
    num5 = poly_mul_trunc([1, -1, -1] + [0] * (deg - 2), C, deg)
    A005 = poly_mul_trunc(num5, inv_1mz, deg)
    # A_008 = ((1 - 2z)*C(z) + z) / (1 - z)
    num8 = poly_mul_trunc([1, -2] + [0] * (deg - 1), C, deg)
    num8[1] += 1
    A008 = poly_mul_trunc(num8, inv_1mz, deg)
    # A_011 = (1 - z)*C(z) + z / (1 - z*(C(z) - 1))
    Cm1 = [0] + C[1:]
    denom11 = [1] + [-x for x in Cm1[:-1]]
    inv11 = poly_inv_trunc(denom11, deg)
    term1 = poly_mul_trunc(one_m_z, C, deg)
    term2 = [0] + inv11[:-1]
    A011 = [term1[i] + term2[i] for i in range(deg + 1)]

    # Theorem 4.9 representatives:
    # Pair 1 (W011): p1 = [12; {0/0,0/2,1/1,2/0,2/2}] = a_{1+4+16+64+256} = a_341
    # Pair 2 (W008): p2 = [21; {0/1,0/2,1/2,2/0}] = d_{2+4+32+64} = d_102
    # Pair 3 (W005): p3 = [21; {0/1,0/2,1/1,1/2,2/0}] = d_{2+4+16+32+64} = d_118
    # Pair 4 (W001): p4 = [21; {0/2,1/0,1/1,2/2}] = d_{4+8+16+256} = d_284
    def zero_seq(pid: int) -> List[int]:
        return [polys_132[pid][n].get(0, 0) for n in range(deg + 1)]

    assert zero_seq(512 + 284) == A001
    assert zero_seq(512 + 118) == A005
    assert zero_seq(512 + 102) == A008
    assert zero_seq(341) == A011

    return {"A001": A001, "A005": A005, "A008": A008, "A011": A011}


def main() -> None:
    t0 = time.perf_counter()

    # 1. Generate Av_n(132) for n = 0..7 and audit all 1,024 mesh patterns
    perms_132 = [gen_av132(n) for n in range(8)]
    cat_expected = [1, 1, 2, 5, 14, 42, 132, 429]
    assert [len(p) for p in perms_132] == cat_expected

    M132, Z132, sigs_M132, sigs_Z132, polys_132 = distribution_vectors(perms_132)
    assert M132 == [1, 1, 1, 23, 85, 91, 91, 91]
    assert Z132 == [1, 1, 1, 5, 17, 23, 23, 23]

    # 2. Verify Corollary 5.2 (exact 48 same-shading codes where [12; m] ~_d [21; m])
    same_shading_132 = [m for m in range(512) if sigs_M132[m] == sigs_M132[512 + m]]
    paper_48 = [
        32, 48, 54, 56, 58, 128, 144, 146, 154, 167, 173, 177, 183, 189, 191, 216,
        227, 233, 243, 247, 249, 251, 253, 255, 292, 308, 316, 318, 358, 360, 390, 433,
        439, 445, 447, 448, 460, 464, 466, 474, 487, 493, 499, 503, 505, 507, 509, 511,
    ]
    assert same_shading_132 == paper_48 and len(same_shading_132) == 48

    # 3. Verify Lemma 2.1 & Remark 2.2: exact 384 = 2^7 + 2^8 occurrence-set classes on Av(132)
    # Two patterns have the same occurrence-set iff identical on all Av_n(132) for n <= 3
    # (Remark 2.2: inserting a single point in a symmetric-difference cell yields length-3 Av(132))
    occ_sigs_132 = []
    # Check directly that cells (1,2)=bit5 and (2,1)=bit7 are forced empty for 12,
    # and cell (0,0)=bit0 is forced empty for 21 across ALL Av_n(132) for n <= 6!
    for n in range(7):
        for pi in perms_132[n]:
            c12, c21 = mesh_counts_all_1024(pi)
            for m in range(512):
                m_clean12 = m & ~((1 << 5) | (1 << 7))
                assert c12[m] == c12[m_clean12]
                m_clean21 = m & ~(1 << 0)
                assert c21[m] == c21[m_clean21]
    # Check occupancy certificate on Av_3(132): every non-forced cell IS occupied in some length-3 perm!
    occ_12_union = 0
    occ_21_union = 0
    for pi in perms_132[3]:
        for i in range(3):
            for j in range(i + 1, 3):
                k = 3 - i - j
                lo, hi = (pi[i], pi[j]) if pi[i] < pi[j] else (pi[j], pi[i])
                ci = 0 if k < i else (1 if k < j else 2)
                cj = 0 if pi[k] < lo else (1 if pi[k] < hi else 2)
                bit = 1 << (3 * ci + cj)
                if pi[i] < pi[j]:
                    occ_12_union |= bit
                else:
                    occ_21_union |= bit
    assert occ_12_union == (511 ^ ((1 << 5) | (1 << 7)))  # exactly 7 active cells
    assert occ_21_union == (511 ^ (1 << 0))               # exactly 8 active cells
    occ_set_classes_132 = (1 << bin(occ_12_union).count("1")) + (1 << bin(occ_21_union).count("1"))
    assert occ_set_classes_132 == 384

    # 4. Verify ALL 52 tree-involution pairs in Table 1 on ALL Av_n(132) for n = 0..6 (205 perms!)
    def pid(kind: str, code: int) -> int:
        return code if kind == "a" else 512 + code

    table1_groups = [
        (phi0, [
            ("a", 86, "a", 71), ("a", 334, "a", 94), ("a", 335, "a", 95),
            ("d", 176, "d", 14), ("d", 228, "d", 30), ("d", 178, "d", 58),
            ("d", 182, "d", 62), ("d", 224, "d", 104), ("d", 226, "d", 106),
            ("d", 230, "d", 110), ("d", 292, "d", 262), ("d", 300, "d", 270),
            ("d", 312, "d", 282), ("d", 406, "d", 286), ("d", 362, "d", 314),
            ("d", 434, "d", 314), ("d", 482, "d", 314), ("d", 334, "d", 316),
            ("d", 366, "d", 318), ("d", 438, "d", 318), ("d", 486, "d", 318),
            ("d", 356, "d", 326),
        ]),
        (phi1, [
            ("d", 106, "a", 67), ("d", 242, "a", 83), ("d", 250, "a", 91),
            ("d", 502, "a", 343), ("d", 446, "a", 350), ("d", 510, "a", 351),
        ]),
        (phi2_mu, [
            ("d", 282, "a", 7), ("d", 398, "a", 30), ("d", 134, "a", 258),
            ("d", 52, "a", 272), ("d", 308, "a", 276), ("d", 188, "a", 282),
            ("d", 508, "a", 287), ("d", 166, "a", 322), ("d", 422, "a", 326),
            ("d", 54, "a", 336), ("d", 310, "a", 340),
        ]),
        (phi3, [
            ("a", 350, "a", 343), ("a", 276, "a", 7), ("a", 277, "a", 30),
            ("a", 285, "a", 31), ("a", 340, "a", 326),
        ]),
        (phi4, [
            ("d", 374, "a", 94), ("d", 382, "a", 95), ("d", 358, "a", 332),
            ("d", 494, "a", 349), ("d", 270, "a", 261), ("d", 326, "a", 268),
            ("d", 372, "a", 270), ("d", 380, "a", 271),
        ]),
    ]
    total_table1_pairs = sum(len(pairs) for _, pairs in table1_groups)
    assert total_table1_pairs == 52

    counts_cache6: Dict[Tuple[int, ...], Tuple[List[int], List[int]]] = {}
    for n in range(7):
        for pi in perms_132[n]:
            counts_cache6[pi] = mesh_counts_all_1024(pi)

    table1_pointwise_checks = 0
    for fn, pairs in table1_groups:
        for n in range(7):
            for pi in perms_132[n]:
                img = fn(pi)
                assert fn(img) == pi  # involutive!
                c_pi = counts_cache6[pi]
                c_img = counts_cache6[img]
                for k1, m1, k2, m2 in pairs:
                    v1 = c_pi[0][m1] if k1 == "a" else c_pi[1][m1]
                    v2 = c_img[0][m2] if k2 == "a" else c_img[1][m2]
                    assert v1 == v2, f"Table 1 fail at {pi}: ({k1}{m1}, {k2}{m2})"
                    table1_pointwise_checks += 1

    # 5. Verify Lemma 4.7 uniform recurrence (65,536 checks) & Corollary 5.4 Wilf GFs
    lem47_checks = check_lemma_4_7_uniform_recurrence(perms_132)
    wilf_gfs = check_cor_5_4_wilf_gfs(polys_132, deg=7)

    # 6. FURTHER QUESTION #3: Exact Av_n(123) forced-empty & n=0..7 distribution/Wilf census!
    perms_123 = [gen_av123(n) for n in range(8)]
    assert [len(p) for p in perms_123] == cat_expected

    occ_12_123 = 0
    occ_21_123 = 0
    for pi in perms_123[3]:
        for i in range(3):
            for j in range(i + 1, 3):
                k = 3 - i - j
                lo, hi = (pi[i], pi[j]) if pi[i] < pi[j] else (pi[j], pi[i])
                ci = 0 if k < i else (1 if k < j else 2)
                cj = 0 if pi[k] < lo else (1 if pi[k] < hi else 2)
                bit = 1 << (3 * ci + cj)
                if pi[i] < pi[j]:
                    occ_12_123 |= bit
                else:
                    occ_21_123 |= bit
    # For Av(123): 12 has cells (0,0)=bit0, (1,1)=bit4, (2,2)=bit8 forced empty (6 active);
    # 21 has ZERO forced-empty cells (all 9 active)! -> 2^6 + 2^9 = 64 + 512 = 576!
    assert occ_12_123 == (511 ^ ((1 << 0) | (1 << 4) | (1 << 8)))
    assert occ_21_123 == 511
    occ_set_classes_123 = (1 << 6) + (1 << 9)
    assert occ_set_classes_123 == 576

    M123, Z123, sigs_M123, sigs_Z123, _ = distribution_vectors(perms_123)
    same_shading_123 = [m for m in range(512) if sigs_M123[m] == sigs_M123[512 + m]]

    payload = {
        "target": "arXiv:2612.02532",
        "title": "Distributions of mesh patterns of short lengths on 132-avoiding permutations",
        "slug": "mesh_patterns_132_123_distributions",
        "av132": {
            "catalan_counts_0_to_7": cat_expected,
            "occ_set_classes": occ_set_classes_132,
            "M_counts_0_to_7": M132,
            "Z_counts_0_to_7": Z132,
            "same_shading_count": len(same_shading_132),
            "table1_pairs": total_table1_pairs,
            "table1_pointwise_checks": table1_pointwise_checks,
            "lemma_4_7_checks": lem47_checks,
            "cor_5_4_wilf_gfs": wilf_gfs,
        },
        "av123_question3": {
            "forced_empty_12_bits": [0, 4, 8],
            "forced_empty_21_bits": [],
            "occ_set_classes": occ_set_classes_123,
            "M_counts_0_to_7": M123,
            "Z_counts_0_to_7": Z123,
            "same_shading_count_up_to_7": len(same_shading_123),
        },
        "overall": "ALL PASS",
    }

    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    cert_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "certificates",
    )
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "mesh_patterns_132_123_distributions_cert.json")
    cert_doc = {
        "sha256": digest,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cert_doc, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"AV132: occ_sets={occ_set_classes_132} M0..7={M132} Z0..7={Z132} same48={len(same_shading_132)} tab1={table1_pointwise_checks} lem47={lem47_checks}")
    print(f"AV123_Q3: occ_sets={occ_set_classes_123} M0..7={M123} Z0..7={Z123} same_n7={len(same_shading_123)}")
    print(f"SHA256: {digest}")
    print(f"ELAPSED_MS: {elapsed_ms}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
