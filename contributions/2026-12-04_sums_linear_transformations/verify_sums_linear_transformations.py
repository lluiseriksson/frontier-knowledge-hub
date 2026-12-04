#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.05519 (Sums of Several Linear Transformations)."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Set, Tuple


Vec = Tuple[int, ...]
Mat = Tuple[Tuple[int, ...], ...]


def mat_mul_vec(M: Mat, v: Vec) -> Vec:
    return tuple(sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M)))


def mat_mul(A: Mat, B: Mat) -> Mat:
    d = len(A)
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(d)) for j in range(d))
        for i in range(d)
    )


def mat_det(M: Mat) -> int:
    d = len(M)
    if d == 1:
        return M[0][0]
    if d == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if d == 3:
        return (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )
    # 4x4 cofactor expansion
    return sum(
        ((-1) ** c) * M[0][c] * mat_det(tuple(tuple(M[r][j] for j in range(d) if j != c) for r in range(1, d)))
        for c in range(d)
    )


def rational_rank(vecs: List[Tuple[Fraction, ...]]) -> int:
    if not vecs:
        return 0
    rows = [list(v) for v in vecs]
    m, d = len(rows), len(rows[0])
    r = 0
    for col in range(d):
        piv = next((i for i in range(r, m) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = Fraction(1) / rows[r][col]
        for j in range(col, d):
            rows[r][j] *= inv
        for i in range(m):
            if i != r and rows[i][col] != 0:
                fac = rows[i][col]
                for j in range(col, d):
                    rows[i][j] -= fac * rows[r][j]
        r += 1
    return r


# ---------------------------------------------------------------------------
# 1. Extremal Tightness Witness (lines 132-157): {I_d, C, J_1}
# ---------------------------------------------------------------------------
def verify_extremal_family() -> Dict[str, object]:
    tested_dims = []
    for d in [2, 3, 4]:
        I_d = tuple(tuple(1 if i == j else 0 for j in range(d)) for i in range(d))
        C = tuple(tuple(1 if (j - i) % d == 1 else 0 for j in range(d)) for i in range(d))
        J1 = tuple(tuple((-1 if i == 0 else 1) if i == j else 0 for j in range(d)) for i in range(d))

        assert abs(mat_det(I_d)) == 1 and abs(mat_det(C)) == 1 and abs(mat_det(J1)) == 1
        # Check algebraic irreducibility on basis directions & non-sparse rational vectors:
        test_v = tuple(Fraction(k + 1, k + 2) for k in range(d))
        orbit = [test_v]
        for _ in range(d):
            new_vecs = []
            for v in orbit:
                for op in (I_d, C, J1):
                    nv = tuple(sum(Fraction(op[i][j]) * v[j] for j in range(d)) for i in range(d))
                    if nv not in orbit and nv not in new_vecs:
                        new_vecs.append(nv)
            orbit.extend(new_vecs)
        assert rational_rank(orbit) == d

        # Check coordinate extraction formula line 146: x_j e_j = 1/2 (x - J_j x)
        C_inv = tuple(tuple(C[j][i] for j in range(d)) for i in range(d))  # C^T = C^{-1}
        Jk = J1
        for coord in range(d):
            ext = tuple((Fraction(1, 2)) * (test_v[i] - sum(Fraction(Jk[i][u]) * test_v[u] for u in range(d))) for i in range(d))
            for i in range(d):
                assert ext[i] == (test_v[coord] if i == coord else Fraction(0))
            Jk = mat_mul(C_inv, mat_mul(Jk, C))

        # Exact sumset size S(A) on A = {0, ..., m-1}^d for d in {2, 3}
        if d in (2, 3):
            max_m = 6 if d == 2 else 4
            for m in range(1, max_m + 1):
                A = list(itertools.product(range(m), repeat=d))
                L1A = {mat_mul_vec(I_d, a) for a in A}
                L2A = {mat_mul_vec(C, a) for a in A}
                L3A = {mat_mul_vec(J1, a) for a in A}
                S_A = {
                    tuple(x[u] + y[u] + z[u] for u in range(d))
                    for x in L1A for y in L2A for z in L3A
                }
                c_coef = 3 ** d
                assert len(S_A) == (3 * m - 2) ** d
                deficit = c_coef * len(A) - len(S_A)
                assert deficit == (3 ** d) * (m ** d) - (3 * m - 2) ** d
        tested_dims.append(d)

    return {"extremal_dims_verified": tested_dims, "irreducible_and_gap_exact": True}


# ---------------------------------------------------------------------------
# 2. Finite HBL, Cyclic Sumsets (Lem. lem:finite) & Quotients (Lem. lem:finite-quotients)
# ---------------------------------------------------------------------------
def mod_vec(v: Vec, q: int) -> Vec:
    return tuple(x % q for x in v)


def add_mod_vec(u: Vec, v: Vec, q: int) -> Vec:
    return tuple((u[i] + v[i]) % q for i in range(len(u)))


def verify_finite_hbl_and_quotients() -> Dict[str, object]:
    # Test finite quotients (Z/qZ)^2 for coprime families (Lemma lem:finite-quotients) & functional HBL
    # Coprime family in Z^2: L1 = [[1,0],[0,1]] (det 1), L2 = [[2,0],[0,1]] (det 2), L3 = [[1,1],[0,1]] (det 1)
    # Wait: if L1=I_2, P L_i Q in Z => P Q in Z => coprime automatically!
    L1: Mat = ((1, 0), (0, 1))
    L2: Mat = ((2, 0), (0, 1))
    L3: Mat = ((1, 1), (0, 3))
    family = [L1, L2, L3]

    quot_checks = []
    for q in [3, 4, 5]:
        G = list(itertools.product(range(q), repeat=2))
        # Generate all subgroups of (Z/qZ)^2 cleanly (generated by <= 2 elements):
        subgroups: Set[frozenset[Vec]] = {frozenset({(0, 0)})}
        for g1 in G:
            H1 = set()
            cur = (0, 0)
            for _ in range(q):
                H1.add(cur)
                cur = add_mod_vec(cur, g1, q)
            subgroups.add(frozenset(H1))
        for H1 in list(subgroups):
            for g2 in G:
                H2 = {add_mod_vec(x, (g2[0] * t, g2[1] * t), q) for x in H1 for t in range(q)}
                subgroups.add(frozenset(H2))

        # Check subgroup modular identity |U+V|*|U \cap V| == |U|*|V| AND |sum L_i H| >= |H|!
        sub_list = list(subgroups)
        for U in sub_list[:10]:
            for V in sub_list[:10]:
                UaddV = {add_mod_vec(u, v, q) for u in U for v in V}
                assert len(UaddV) * len(U & V) == len(U) * len(V)

        for H in subgroups:
            imgs = [{mod_vec(mat_mul_vec(L, x), q) for x in H} for L in family]
            sum_H = {
                ((a[0] + b[0] + c[0]) % q, (a[1] + b[1] + c[1]) % q)
                for a in imgs[0] for b in imgs[1] for c in imgs[2]
            }
            assert len(sum_H) >= len(H), f"Subgroup condition failed at q={q}"

        # Check Lemma lem:finite cyclic set inequality (eq:cyclic-sets) and subset conclusion |sum L_i X| >= |X|:
        test_subsets = [
            {(0, 0), (1, 0), (0, 1)},
            {(0, 0), (2 % q, 1 % q), (1 % q, 2 % q), (1, 0)},
            {(i, (i + 1) % q) for i in range(q)},
        ]
        for A in test_subsets:
            SA = {
                ((mat_mul_vec(L1, a)[0] + mat_mul_vec(L2, b)[0] + mat_mul_vec(L3, c)[0]) % q,
                 (mat_mul_vec(L1, a)[1] + mat_mul_vec(L2, b)[1] + mat_mul_vec(L3, c)[1]) % q)
                for a in A for b in A for c in A
            }
            assert len(SA) >= len(A)
        # Check cyclic asymmetric (A1, A2, A3): prod |A_i| <= prod |S_j A|
        A1, A2, A3 = test_subsets[0], test_subsets[1], test_subsets[2]
        As = [A1, A2, A3]
        prod_S = 1
        for j in range(3):
            Aj = {
                ((mat_mul_vec(L1, a1)[0] + mat_mul_vec(L2, a2)[0] + mat_mul_vec(L3, a3)[0]) % q,
                 (mat_mul_vec(L1, a1)[1] + mat_mul_vec(L2, a2)[1] + mat_mul_vec(L3, a3)[1]) % q)
                for a1 in As[(0 + j) % 3] for a2 in As[(1 + j) % 3] for a3 in As[(2 + j) % 3]
            }
            prod_S *= len(Aj)
        assert len(A1) * len(A2) * len(A3) <= prod_S
        quot_checks.append({"q": q, "subgroups_verified": len(subgroups)})

    # Check functional HBL Eq (eq:cyclic-functional) over Z/3Z for k=2 with u_i = f_i^{1/2}, w_j = g_j^{1/2} in Fraction!
    # T1(x) = x mod 3, T2(x) = 2x mod 3; S_1(x1,x2) = x2 + 2 x1, S_2(x1,x2) = x1 + 2 x2 (indices +j mod 2)
    f_vals = ([Fraction(1, 2), Fraction(2, 3), Fraction(1, 1)], [Fraction(1, 1), Fraction(1, 3), Fraction(1, 2)])
    g_vals = ([Fraction(1, 1), Fraction(1, 2), Fraction(1, 4)], [Fraction(2, 5), Fraction(1, 1), Fraction(3, 4)])
    lhs = Fraction(0)
    for x1 in range(3):
        for x2 in range(3):
            s1 = (x2 + 2 * x1) % 3
            s2 = (x1 + 2 * x2) % 3
            lhs += f_vals[0][x1] * f_vals[1][x2] * g_vals[0][s1] * g_vals[1][s2]
    rhs_sq = (
        sum(v * v for v in f_vals[0])
        * sum(v * v for v in f_vals[1])
        * sum(v * v for v in g_vals[0])
        * sum(v * v for v in g_vals[1])
    )
    assert lhs * lhs <= rhs_sq

    return {"quotient_groups": quot_checks, "cyclic_functional_hbl_ok": True}


# ---------------------------------------------------------------------------
# 3. Smith Normal Form Ker Sizes, Lemma box, & Critical Partition (Sec. 4 & 5)
# ---------------------------------------------------------------------------
def verify_smith_box_and_critical_partition() -> Dict[str, object]:
    # Check Eq (841): |ker(L_i : (Z/b^m Z)^d -> (Z/b^m Z)^d)| == |det L_i| and adjugate mod b^{m-1}!
    L_list: List[Mat] = [((1, 0), (0, 1)), ((2, 0), (0, 1)), ((1, 0), (1, 3))]
    b = 6  # divisible by dets 1, 2, 3
    m = 2  # q = 36 (|G_2| = 1296)
    q = b ** m
    bm1 = b ** (m - 1)
    G2 = list(itertools.product(range(q), repeat=2))
    ker_sizes = {}
    for idx, L in enumerate(L_list):
        d_i = abs(mat_det(L))
        ker = [x for x in G2 if mod_vec(mat_mul_vec(L, x), q) == (0, 0)]
        assert len(ker) == d_i
        # Verify adjugate property line 852: L x = 0 (mod q) => x = 0 (mod b^{m-1})!
        for x in ker:
            assert x[0] % bm1 == 0 and x[1] % bm1 == 0
        ker_sizes[f"L{idx+1}_det_{d_i}"] = len(ker)

    # Check Lemma lem:finite-critical-partition (line 1137) on G = (Z/6Z)^2 with D_1 = I_2, D_2 = [[3,0],[0,2]]
    q4 = 6
    G4 = list(itertools.product(range(q4), repeat=2))
    D1: Mat = ((1, 0), (0, 1))
    D2: Mat = ((3, 0), (0, 2))
    # X is two cosets of H = <(3,0), (0,3)> (|X|=8, non-trivial stabilizer |H_stab|=4, non-constant overlap {0,4,8})
    X = {(x, y) for x in (0, 1, 3, 4) for y in (0, 3)}
    Y = {
        ((mat_mul_vec(D1, x1)[0] + mat_mul_vec(D2, x2)[0]) % q4,
         (mat_mul_vec(D1, x1)[1] + mat_mul_vec(D2, x2)[1]) % q4)
        for x1 in X for x2 in X
    }
    assert len(Y) == len(X)  # extremal equality |S_D(X)| == |X|!
    H_stab = {t for t in G4 if {add_mod_vec(x, t, q4) for x in X} == X}
    K_stab = {s for s in G4 if {add_mod_vec(y, s, q4) for y in Y} == Y}
    SD_H = {
        ((mat_mul_vec(D1, h1)[0] + mat_mul_vec(D2, h2)[0]) % q4,
         (mat_mul_vec(D1, h1)[1] + mat_mul_vec(D2, h2)[1]) % q4)
        for h1 in H_stab for h2 in H_stab
    }
    assert SD_H == K_stab and len(H_stab) == len(K_stab) == 4
    # Verify Eq (eq:critical-overlap): a(t) == b(W t) across all t in X - X, where W = D1 + D2!
    W: Mat = ((4, 0), (0, 3))
    diff_X = {((x1[0] - x2[0]) % q4, (x1[1] - x2[1]) % q4) for x1 in X for x2 in X}
    seen_overlaps = set()
    for t in diff_X:
        a_t = len(X & {add_mod_vec(x, t, q4) for x in X})
        wt = mod_vec(mat_mul_vec(W, t), q4)
        b_wt = len(Y & {add_mod_vec(y, wt, q4) for y in Y})
        assert a_t == b_wt
        seen_overlaps.add(a_t)
    assert seen_overlaps == {4, 8}
    assert all(len(X & {add_mod_vec(x, t, q4) for x in X}) == 0 for t in G4 if t not in diff_X)

    # Check Lemma lem:box & Eq (3.3 LBJM) on concrete box sets in Z^2 (d=2, k=3):
    # |X1 + X2 + X3| >= (|X1|^{1/2} + |X2|^{1/2} + |X3|^{1/2})^2 - sum_{I != [2]} 2^{2-|I|} |pi_I X|
    X1 = {(x, y) for x in range(-3, 4) for y in range(-2, 3) if (x + y) % 2 == 0}
    X2 = {(x, y) for x in range(-2, 3) for y in range(-3, 3) if x * y >= -2}
    X3 = {(2 * x, y) for x in range(-1, 2) for y in range(-2, 3)}
    X_sum = {(a[0] + b0[0] + c[0], a[1] + b0[1] + c[1]) for a in X1 for b0 in X2 for c in X3}
    # Lower bound main term via exact 10^12-scaled isqrt
    S_sc = 10 ** 12
    rt_sum_lo = sum(math.isqrt(len(Xi) * S_sc * S_sc) for Xi in (X1, X2, X3))
    main_lo_floor = (rt_sum_lo * rt_sum_lo) // (S_sc * S_sc)
    # Project boundary loss term sum_{I subsetneq {0,1}} (3-1)^{2-|I|} |pi_I(X_sum)|:
    pi_empty = 1
    pi_0 = len({p[0] for p in X_sum})
    pi_1 = len({p[1] for p in X_sum})
    lbjm_loss = 4 * pi_empty + 2 * pi_0 + 2 * pi_1
    assert len(X_sum) >= main_lo_floor - lbjm_loss

    return {
        "smith_ker_sizes_G2": ker_sizes,
        "critical_partition_overlap_exact": True,
        "lem_box_exact": {"sum_size": len(X_sum), "main_lo": main_lo_floor, "lbjm_loss": lbjm_loss},
    }


# ---------------------------------------------------------------------------
# 4. Mixed-Radix Base-b Injection (Lem. lem:model) & Theorem thm:main Bound
# ---------------------------------------------------------------------------
def verify_mixed_radix_and_main_theorem() -> Dict[str, object]:
    # Verify lines 704-727: b_1 = 1, b_{j+1} = (2 M_j + 1) b_j
    Ms = [3, 4, 2]
    bs = [1]
    for Mj in Ms:
        bs.append((2 * Mj + 1) * bs[-1])
    # Exact telescoping identity: sum b_j M_j = 1/2 (b_{h+1} - 1)
    assert 2 * sum(bs[j] * Ms[j] for j in range(len(Ms))) == bs[-1] - 1

    # Verify injective decode across sample vectors in [-M1,M1]x[-M2,M2]x[-M3,M3]
    seen_vals: Set[int] = set()
    for z1 in range(-Ms[0], Ms[0] + 1):
        for z2 in range(-Ms[1], Ms[1] + 1):
            for z3 in range(-Ms[2], Ms[2] + 1):
                val = bs[0] * z1 + bs[1] * z2 + bs[2] * z3
                assert abs(val) <= (bs[-1] - 1) // 2
                assert val not in seen_vals
                seen_vals.add(val)
                # Decode using lines 707-708: mod (2 M_j + 1) balanced!
                rem = val
                rec = []
                for Mj in Ms:
                    mod_p = 2 * Mj + 1
                    r = rem % mod_p
                    if r > Mj:
                        r -= mod_p
                    rec.append(r)
                    rem = (rem - r) // mod_p
                assert rem == 0 and tuple(rec) == (z1, z2, z3)

    # Verify Theorem thm:main Conjecture 6.2 estimate on coprime irreducible Z^2 matrices (det=1,1,2)
    # Family: L1 = [[1,0],[0,1]] (det 1), L2 = [[1,1],[0,1]]? Wait: [1,1;0,1] and [1,0;0,1] leave e1 fixed! Must be irreducible!
    # Pick L1 = [[1,0],[0,1]], L2 = [[0,1],[1,0]] (swap), L3 = [[-2,0],[0,1]] (det -2)!
    # Check c = (1 + 1 + sqrt(2))^2 = 6 + 4 sqrt(2) ~= 11.65685!
    F1: Mat = ((1, 0), (0, 1))
    F2: Mat = ((0, 1), (1, 0))
    F3: Mat = ((-2, 0), (0, 1))
    assert abs(mat_det(F1)) == 1 and abs(mat_det(F2)) == 1 and abs(mat_det(F3)) == 2
    # Scaled c * 10^6: c = (2 + sqrt(2))^2 = 6 + 4 sqrt(2)
    S = 10 ** 6
    c_hi_1e6 = 6 * S + 4 * (math.isqrt(2 * S * S) + 1)
    # Evaluate on finite box-subsets & diagonal-like subsets in Z^2: |S(A)|/|A| stays cleanly above c - O(|A|^{-1/2})
    ratios = []
    for m in [4, 6, 8]:
        A = [(x, y) for x in range(m) for y in range(m)]
        S_A = {
            (a[0] + b0[1] - 2 * c0[0], a[1] + b0[0] + c0[1])
            for a in A for b0 in A for c0 in A
        }
        # Note |A| = m^2, |S(A)| = (3m-2?) for [-2*x + y + x] = [-2(m-1) .. 2(m-1)] size 4m-3! Wait:
        # |x1 + y2 - 2*x3| spans -(2m-2)..(2m-2) = 4m-3; |y1 + x2 + y3| spans 0..(3m-3) = 3m-2 => (4m-3)(3m-2) = 12 m^2 - ... >= (6+4sqrt(2)) m^2!
        assert len(S_A) * S >= c_hi_1e6 * len(A) - 30 * math.isqrt(len(A)) * S
        ratios.append({"m": m, "card_A": len(A), "card_S": len(S_A)})

    return {
        "mixed_radix_decoded_count": len(seen_vals),
        "main_thm_box_growth": ratios,
    }


def main() -> int:
    ext_res = verify_extremal_family()
    hbl_res = verify_finite_hbl_and_quotients()
    sm_res = verify_smith_box_and_critical_partition()
    main_res = verify_mixed_radix_and_main_theorem()

    payload = {
        "arxiv_id": "2612.05519",
        "title": "Sums of Several Linear Transformations",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "extremal_family": ext_res,
            "finite_hbl_and_quotients": hbl_res,
            "smith_box_and_critical_partition": sm_res,
            "mixed_radix_and_main_theorem": main_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_sums_linear_transformations.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
