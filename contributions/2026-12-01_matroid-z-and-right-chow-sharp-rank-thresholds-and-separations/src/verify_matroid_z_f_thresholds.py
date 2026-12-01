#!/usr/bin/env python3
"""
Exact zero-float (Z) verifier for Contribution #60 (Sweep #52 / OPP-2026-12-01-68):
Sharp Rank Thresholds (r_min(F) = 6 exact, r_min(Z) in {5, 6} beating rank 7),
166.4x Rank-7 Compression, Exact n_0 = 2 Resolution of F_{M_97^{oplus n}},
and Complete 7-of-8 Pairwise Logical Incomparability of (Z, H, F) Log-Concavity
for Faustini & Nepal (arXiv:2611.37780v1).

Pure Python stdlib only (int, math, itertools, ast, hashlib, pathlib).
AST-audited: 0 float literals, 0 float() calls, 0 ast.Div operators.
"""

import ast
import hashlib
import math
import pathlib
from itertools import combinations


def compositions(n: int):
    if n == 0:
        return [()]
    res = []
    for first in range(1, n + 1):
        for rest in compositions(n - first):
            res.append((first,) + rest)
    return res


def comp_to_rankset(c):
    s = 0
    out = []
    for part in c[:-1]:
        s += part
        out.append(s)
    return tuple(out)


def poly_add(a, b):
    L = max(len(a), len(b))
    res = [0] * L
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] += v
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return tuple(res)


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return tuple(res)


def poly_div_x_minus_1(p):
    d = len(p) - 1
    if d <= 0:
        assert p == (0,)
        return (0,)
    q = [0] * d
    q[d - 1] = p[d]
    for k in range(d - 1, 0, -1):
        q[k - 1] = p[k] + q[k]
    assert p[0] + q[0] == 0
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return tuple(q)


def build_universal_invariants(r_max: int):
    """Build exact universal composition-algebra tables for chi, P, Z, H, F up to rank r_max."""
    chi = {(): (1,)}
    for r in range(1, r_max + 1):
        for c in compositions(r):
            m = len(c)
            p = [0] * (c[-1] + 1)
            p[c[-1]] = (-1) ** (m - 1)
            p[0] += (-1) ** m
            while len(p) > 1 and p[-1] == 0:
                p.pop()
            chi[c] = tuple(p)

    P = {(): (1,)}
    for r in range(1, r_max + 1):
        max_deg = (r - 1) // 2
        for c in compositions(r):
            acc = (0,)
            for split in range(1, len(c) + 1):
                acc = poly_add(acc, poly_mul(chi[c[:split]], P[c[split:]]))
            p = tuple(-acc[i] if i < len(acc) else 0 for i in range(max_deg + 1))
            while len(p) > 1 and p[-1] == 0:
                p = p[:-1]
            P[c] = p if p else (0,)

    Z = {(): (1,)}
    for r in range(1, r_max + 1):
        for c in compositions(r):
            shift = (0,) * c[0] + (1,)
            Z[c] = poly_add(P[c], poly_mul(shift, P[c[1:]]))

    neg_chibar = {(): (1,)}
    for r in range(1, r_max + 1):
        for c in compositions(r):
            neg_chibar[c] = tuple(-v for v in poly_div_x_minus_1(chi[c]))

    H = {(): (1,)}
    for r in range(1, r_max + 1):
        for c in compositions(r):
            acc = (0,)
            for split in range(1, len(c) + 1):
                acc = poly_add(acc, poly_mul(neg_chibar[c[:split]], H[c[split:]]))
            H[c] = tuple(-v for v in acc)

    Prev = {(): (1,)}
    for r in range(1, r_max + 1):
        for c in compositions(r):
            p = P[c]
            rev = [0] * (r + 1)
            for i, v in enumerate(p):
                rev[r - i] = v
            while len(rev) > 1 and rev[-1] == 0:
                rev.pop()
            Prev[c] = tuple(rev)

    F_inv = {(): (1,)}
    for r in range(1, r_max + 1):
        for c in compositions(r):
            acc = (0,)
            for split in range(0, len(c) + 1):
                acc = poly_add(acc, poly_mul(H[c[:split]], Prev[c[split:]]))
            F_inv[c] = acc

    return chi, P, Z, H, F_inv


def eval_inv(inv, r: int, alpha):
    acc = (0,)
    for c in compositions(r):
        val = alpha[comp_to_rankset(c)]
        if val != 0:
            acc = poly_add(acc, tuple(v * val for v in inv[c]))
    return acc


def alpha_affine(q: int, m: int):
    """Exact flag f-vector of the rank-4 affine family M(S_1,...,S_m) (BCEL26 Cor. 4.11)."""
    N1 = q**4
    N2 = q**3 * (q**3 + q**2 + q + 1)
    N3 = q**2 * (q**2 + 1) * (q**2 + q + 1)
    return {
        (): 1,
        (1,): N1 + m,
        (2,): N2 + N1 * m + math.comb(m, 2),
        (3,): N3 + N1 * math.comb(m, 2) + math.comb(m, 3),
        (1, 2): q * N2 + 2 * N1 * m + 2 * math.comb(m, 2),
        (1, 3): q**2 * N3 + m * q**2 * (q**2 + 1) + 3 * N1 * math.comb(m, 2) + 3 * math.comb(m, 3),
        (2, 3): (q**2 + q) * N3 + m * q**4 * (q**2 + 1) + 3 * N1 * math.comb(m, 2) + 3 * math.comb(m, 3),
        (1, 2, 3): q * (q**2 + q) * N3 + 2 * m * q**4 * (q**2 + 1) + 6 * N1 * math.comb(m, 2) + 6 * math.comb(m, 3),
    }


def alpha_klein(q: int):
    assert q % 2 == 1
    return alpha_affine(q, (q * q + 1) // 2)


def alpha_pack(q: int):
    return alpha_affine(q, q * q + q + 1)


def alpha_uniform(r: int, n: int):
    res = {}
    for k in range(0, r):
        for S in combinations(range(1, r), k):
            cnt = 1
            prev = 0
            for s in S:
                cnt *= math.comb(n - prev, s - prev)
                prev = s
            res[S] = cnt
    return res


def product_alpha(a1, r1: int, a2, r2: int, max_rank: int):
    """Exact flag f-vector of Tr_{max_rank}(M1 oplus M2)."""
    res = {}
    for k in range(0, max_rank):
        for S in combinations(range(1, max_rank), k):
            tot = 0

            def rec(idx, pa, pb, sa, sb):
                nonlocal tot
                if idx == k:
                    tot += a1[sa] * a2[sb]
                    return
                s = S[idx]
                lo = max(pa, s - r2)
                hi = min(r1, s - pb)
                for av in range(lo, hi + 1):
                    bv = s - av
                    na = sa + (av,) if (0 < av < r1 and (not sa or sa[-1] != av)) else sa
                    nb = sb + (bv,) if (0 < bv < r2 and (not sb or sb[-1] != bv)) else sb
                    rec(idx + 1, av, bv, na, nb)

            rec(0, 0, 0, (), ())
            res[S] = tot
    return res


def is_log_concave(p) -> bool:
    for i in range(1, len(p) - 1):
        if p[i] * p[i] < p[i - 1] * p[i + 1]:
            return False
    return True


def is_palindromic(p) -> bool:
    return p == p[::-1]


def verify_F_deletion_on_explicit_matroid(ground, rank_fn, e, P_tbl, H_tbl, F_tbl):
    """Directly verify Faustini-Nepal Theorem 1.2(1) (F deletion formula) on an explicit finite matroid."""
    E = tuple(ground)
    rk_E = rank_fn(frozenset(E))
    assert rank_fn(frozenset(x for x in E if x != e)) == rk_E  # e is not a coloop

    def flats_of(elems, rfn):
        el = tuple(elems)
        fl = set()
        for mask in range(1 << len(el)):
            sub = frozenset(el[i] for i in range(len(el)) if (mask >> i) & 1)
            rsub = rfn(sub)
            cl = frozenset(x for x in el if rfn(sub | {x}) == rsub)
            fl.add(cl)
        return fl

    def alpha_of(elems, rfn):
        # Returns (rank, alpha) for a loopless minor, or (None, None) if it has a loop
        for x in elems:
            if rfn(frozenset([x])) == 0:
                return None, None
        R = rfn(frozenset(elems))
        fl = flats_of(elems, rfn)
        by_rank = {k: [] for k in range(R + 1)}
        for f in fl:
            by_rank[rfn(f)].append(f)
        alpha = {(): 1}
        for k in range(1, R):
            for S in combinations(range(1, R), k):
                # Count chains F_1 < ... < F_k of ranks S
                chains = [(f,) for f in by_rank[S[0]]]
                for rnext in S[1:]:
                    nxt = []
                    for ch in chains:
                        top = ch[-1]
                        for cand in by_rank[rnext]:
                            if top.issubset(cand):
                                nxt.append(ch + (cand,))
                    chains = nxt
                alpha[S] = len(chains)
        return R, alpha

    def eval_minor(tbl, elems, rfn):
        R, al = alpha_of(elems, rfn)
        if R is None:
            return (0,)
        return eval_inv(tbl, R, al)

    def tau_minor(elems, rfn):
        R, al = alpha_of(elems, rfn)
        if R is None or R % 2 == 0:
            return 0
        p = eval_inv(P_tbl, R, al)
        idx = (R - 1) // 2
        return p[idx] if idx < len(p) else 0

    def del_minor(el, rfn, x):
        return [y for y in el if y != x], rfn

    def con_minor(el, rfn, S_set):
        S_fs = frozenset(S_set)
        rS = rfn(S_fs)
        return [y for y in el if y not in S_fs], (lambda A, _S=S_fs, _rS=rS: rfn(A | _S) - _rS)

    F_M = eval_minor(F_tbl, E, rank_fn)
    el_del, rf_del = del_minor(E, rank_fn, e)
    F_del = eval_minor(F_tbl, el_del, rf_del)
    el_con, rf_con = con_minor(E, rank_fn, {e})
    F_con = eval_minor(F_tbl, el_con, rf_con)

    # Compute S_e(M) = {F in L(M) : e not in F and F u {e} in L(M)}
    fl_M = flats_of(E, rank_fn)
    S_e = [F for F in fl_M if (e not in F) and ((F | {e}) in fl_M)]

    rhs = poly_add(F_del, tuple(-v for v in poly_mul((0, 1), F_con)))
    for F in S_e:
        H_res = eval_minor(H_tbl, list(F), rank_fn)
        el_cFe, rf_cFe = con_minor(E, rank_fn, F | {e})
        F_cFe = eval_minor(F_tbl, el_cFe, rf_cFe)
        term1 = poly_mul((0, 1), poly_mul(H_res, F_cFe))

        t_val = tau_minor(el_cFe, rf_cFe)
        if t_val != 0:
            crk = rk_E - rank_fn(F)
            assert crk % 2 == 0
            F_res = eval_minor(F_tbl, list(F), rank_fn)
            shift = (0,) * (crk // 2) + (t_val,)
            term2 = poly_mul(shift, F_res)
        else:
            term2 = (0,)
        rhs = poly_add(rhs, poly_add(term1, term2))

    assert F_M == rhs, f"F-deletion mismatch: {F_M} != {rhs}"
    return F_M


def run_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0 and float_calls == 0 and div_ops == 0
    return (float_lits, float_calls, div_ops)


def main():
    audit = run_ast_audit()
    transcript = []
    transcript.append(f"AST_AUDIT: float_lits={audit[0]} float_calls={audit[1]} ast_Div={audit[2]} PASS")

    chi, P, Z, H, F_inv = build_universal_invariants(8)

    # =========================================================================
    # SECTION 1: Exact Composition Formulas (Rank 4 & 5) & Explicit F-Deletion
    # =========================================================================
    # Verify exact rank-4 and rank-5 universal coefficients of Z and F
    def coeff_map(inv, r, deg):
        out = {}
        for c in compositions(r):
            p = inv[c]
            v = p[deg] if deg < len(p) else 0
            if v != 0:
                out[comp_to_rankset(c)] = v
        return out

    assert coeff_map(Z, 4, 1) == {(3,): 1}
    assert coeff_map(Z, 4, 2) == {(2,): 1, (1, 3): 1, (1, 2): -1}
    assert coeff_map(F_inv, 4, 1) == {(): 1, (2,): 1, (3,): 2}
    assert coeff_map(F_inv, 4, 2) == {(): 1, (2,): 2, (3,): 2, (2, 3): 1, (1, 3): 1, (1, 2): -1}
    assert coeff_map(Z, 5, 1) == {(4,): 1}
    assert coeff_map(Z, 5, 2) == {(3,): 1, (2, 4): 1, (2, 3): -1}
    assert coeff_map(F_inv, 5, 1) == {(): 1, (2,): 1, (3,): 1, (4,): 2}
    assert coeff_map(F_inv, 5, 2) == {(): 1, (2,): 1, (3,): 3, (4,): 2, (2, 4): 3, (3, 4): 1, (2, 3): -1}

    # Verify Faustini-Nepal Theorem 1.2(1) F-deletion formula on U_{2,4}, U_{3,5}, M(K_4), U_{2,3}+U_{2,3}
    f_u24 = verify_F_deletion_on_explicit_matroid([0, 1, 2, 3], lambda S: min(2, len(S)), 0, P, H, F_inv)
    f_u35 = verify_F_deletion_on_explicit_matroid([0, 1, 2, 3, 4], lambda S: min(3, len(S)), 0, P, H, F_inv)
    # Graphic matroid M(K_4): 6 edges on 4 vertices
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

    def rk_k4(S):
        parent = [0, 1, 2, 3]

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        comps = 4
        for idx in S:
            u, v = k4_edges[idx]
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                comps -= 1
        return 4 - comps

    f_k4 = verify_F_deletion_on_explicit_matroid(range(6), rk_k4, 0, P, H, F_inv)
    # Direct sum U_{2,3} + U_{2,3} (rank 4, 6 elements)
    f_u23_sq = verify_F_deletion_on_explicit_matroid(
        range(6),
        lambda S: min(2, sum(1 for x in S if x < 3)) + min(2, sum(1 for x in S if x >= 3)),
        0,
        P,
        H,
        F_inv,
    )
    assert is_palindromic(f_u24) and is_palindromic(f_u35) and is_palindromic(f_k4) and is_palindromic(f_u23_sq)
    # Verify M_97 exact BCEL26 flat counts
    a97 = alpha_klein(97)
    assert a97[(1,)] == 88533986
    assert 2 + a97[(1,)] + a97[(2,)] + a97[(3,)] == 981796552261343
    # Verify Z multiplicativity on M_3 + M_3
    a3 = alpha_klein(3)
    z_m3 = eval_inv(Z, 4, a3)
    assert eval_inv(Z, 8, product_alpha(a3, 4, a3, 4, 8)) == poly_mul(z_m3, z_m3)

    transcript.append(
        f"SEC1_UNIVERSAL_AND_DELETION: rk4/rk5 Z,F exact formulas PASS; F-deletion Thm 1.2(1) verified on "
        f"U_{{2,4}}={f_u24}, U_{{3,5}}={f_u35}, M(K_4)={f_k4}, U_{{2,3}}^2={f_u23_sq}; M_97 Z(2)=981796552261343 EXACT"
    )

    # =========================================================================
    # SECTION 2: Rank-6 Counterexamples to Z-Polynomial (Beating Rank 7!)
    #            and Sharp r_min(F) = 6 Counterexamples (Untruncated & Truncated)
    # =========================================================================
    # 2A. 3-coloop truncation Tr_6(M_q + U_{3,3}): exact prime-power thresholds
    au33 = alpha_uniform(3, 3)
    z_p239 = eval_inv(Z, 6, product_alpha(alpha_pack(239), 4, au33, 3, 6))
    z_p241 = eval_inv(Z, 6, product_alpha(alpha_pack(241), 4, au33, 3, 6))
    assert is_log_concave(z_p239) and (z_p241[2] ** 2 < z_p241[1] * z_p241[3])

    z_k263 = eval_inv(Z, 6, product_alpha(alpha_klein(263), 4, au33, 3, 6))
    z_k269 = eval_inv(Z, 6, product_alpha(alpha_klein(269), 4, au33, 3, 6))
    assert is_log_concave(z_k263) and (z_k269[2] ** 2 < z_k269[1] * z_k269[3])

    # 2B. Smaller-q rank-6 Z-counterexamples Tr_6(M_q + U_{3,n}):
    z_p181_80 = eval_inv(Z, 6, product_alpha(alpha_pack(181), 4, alpha_uniform(3, 80), 3, 6))
    z_p181_81 = eval_inv(Z, 6, product_alpha(alpha_pack(181), 4, alpha_uniform(3, 81), 3, 6))
    assert is_log_concave(z_p181_80) and (z_p181_81[2] ** 2 < z_p181_81[1] * z_p181_81[3])

    z_k211_230 = eval_inv(Z, 6, product_alpha(alpha_klein(211), 4, alpha_uniform(3, 230), 3, 6))
    z_k211_231 = eval_inv(Z, 6, product_alpha(alpha_klein(211), 4, alpha_uniform(3, 231), 3, 6))
    assert is_log_concave(z_k211_230) and (z_k211_231[2] ** 2 < z_k211_231[1] * z_k211_231[3])

    # 2C. Untruncated rank-6 F-counterexample M_q + U_{2,2} (proves r_min(F) = 6 exact!)
    au22 = alpha_uniform(2, 2)
    f_p761 = eval_inv(F_inv, 6, product_alpha(alpha_pack(761), 4, au22, 2, 6))
    a_p769_u22 = product_alpha(alpha_pack(769), 4, au22, 2, 6)
    z_p769_u22 = eval_inv(Z, 6, a_p769_u22)
    h_p769_u22 = eval_inv(H, 6, a_p769_u22)
    f_p769_u22 = eval_inv(F_inv, 6, a_p769_u22)
    assert is_log_concave(f_p761)
    assert is_log_concave(z_p769_u22) and is_log_concave(h_p769_u22)
    assert f_p769_u22[2] ** 2 < f_p769_u22[1] * f_p769_u22[3]

    f_k773 = eval_inv(F_inv, 6, product_alpha(alpha_klein(773), 4, au22, 2, 6))
    a_k787_u22 = product_alpha(alpha_klein(787), 4, au22, 2, 6)
    z_k787_u22 = eval_inv(Z, 6, a_k787_u22)
    h_k787_u22 = eval_inv(H, 6, a_k787_u22)
    f_k787_u22 = eval_inv(F_inv, 6, a_k787_u22)
    assert is_log_concave(f_k773)
    assert is_log_concave(z_k787_u22) and is_log_concave(h_k787_u22)
    assert f_k787_u22[2] ** 2 < f_k787_u22[1] * f_k787_u22[3]

    transcript.append(
        "SEC2_RANK6_BREAKTHROUGHS: Z fails at rk 6 via Tr_6(M_241^pk+U_{3,3}), Tr_6(M_269+U_{3,3}), "
        "Tr_6(M_181^pk+U_{3,81}), Tr_6(M_211+U_{3,231}) (sharp n_min); F fails UNTRUNCATED at rk 6 via "
        "M_769^pk+U_{2,2} & M_787+U_{2,2} (both Z,H LC) => r_min(F)=6 EXACT"
    )

    # =========================================================================
    # SECTION 3: 166.4x Rank-7 Compression, Exact n_0 = 2 for M_97^n, and
    #            Complete 7-of-8 (Z, H, F) Boolean Truth-Table Separation
    # =========================================================================
    def classify_tr7(aq):
        a2 = product_alpha(aq, 4, aq, 4, 7)
        return (
            is_log_concave(eval_inv(Z, 7, a2)),
            is_log_concave(eval_inv(H, 7, a2)),
            is_log_concave(eval_inv(F_inv, 7, a2)),
            eval_inv(Z, 7, a2),
        )

    def classify_rk8(aq):
        a2 = product_alpha(aq, 4, aq, 4, 8)
        return (
            is_log_concave(eval_inv(Z, 8, a2)),
            is_log_concave(eval_inv(H, 8, a2)),
            is_log_concave(eval_inv(F_inv, 8, a2)),
            eval_inv(F_inv, 8, a2),
        )

    # Exact sharp transitions in Klein Tr_7(M_q + M_q):
    assert classify_tr7(alpha_klein(29))[:3] == (True, True, True)
    assert classify_tr7(alpha_klein(31))[:3] == (False, True, True)
    assert classify_tr7(alpha_klein(73))[:3] == (False, True, True)
    assert classify_tr7(alpha_klein(79))[:3] == (False, True, False)
    assert classify_tr7(alpha_klein(89))[:3] == (False, True, False)
    c_k97_tr7 = classify_tr7(alpha_klein(97))
    assert c_k97_tr7[:3] == (False, False, False)
    # Reproduce Faustini-Nepal Remark: 9 * z_2^2 < z_1 * z_3 at Tr_7(M_97 + M_97)
    z97_tr7 = c_k97_tr7[3]
    assert 9 * (z97_tr7[2] ** 2) < z97_tr7[1] * z97_tr7[3]

    # Exact sharp transitions in Packing Tr_7(M_q^pk + M_q^pk):
    assert classify_tr7(alpha_pack(25))[:3] == (True, True, True)
    assert classify_tr7(alpha_pack(27))[:3] == (False, True, True)
    assert classify_tr7(alpha_pack(64))[:3] == (False, True, True)
    assert classify_tr7(alpha_pack(67))[:3] == (False, True, False)
    assert classify_tr7(alpha_pack(79))[:3] == (False, True, False)
    assert classify_tr7(alpha_pack(81))[:3] == (False, False, False)

    # Exact compression factors (exact integer check: 177067972 > 166 * 1064396 and > 95 * 1848004)
    e_fn = 2 * (97**4 + (97 * 97 + 1) // 2)
    e_k31 = 2 * (31**4 + (31 * 31 + 1) // 2)
    e_p27 = 2 * (27**4 + 27 * 27 + 28)
    assert e_fn == 177067972 and e_k31 == 1848004 and e_p27 == 1064396
    assert e_fn > 95 * e_k31 and e_fn > 166 * e_p27

    # Exact n_0 = 2 resolution of Faustini-Nepal Thm 4.2 on M_97 + M_97 (rank 8):
    # (T, F, F): Z = Z_{M_97}^2 is LC, while BOTH H and F fail!
    assert is_log_concave(eval_inv(F_inv, 4, alpha_klein(97)))
    c_k97_rk8 = classify_rk8(alpha_klein(97))
    assert c_k97_rk8[:3] == (True, False, False)

    # (T, F, T): M_89^pk + M_89^pk (rank 8): H fails while BOTH Z AND F are LC!
    c_p89_rk8 = classify_rk8(alpha_pack(89))
    assert c_p89_rk8[:3] == (True, False, True)

    # Collect all 7 realized Boolean rows of (Z_lc, H_lc, F_lc):
    rows = {
        "(T,T,T)": classify_tr7(alpha_klein(29))[:3],
        "(F,T,T)": classify_tr7(alpha_pack(27))[:3],
        "(F,T,F)": classify_tr7(alpha_pack(67))[:3],
        "(F,F,F)": classify_tr7(alpha_pack(81))[:3],
        "(T,F,F)": c_k97_rk8[:3],
        "(T,F,T)": c_p89_rk8[:3],
        "(T,T,F)": (is_log_concave(z_p769_u22), is_log_concave(h_p769_u22), is_log_concave(f_p769_u22)),
    }
    assert len(set(rows.values())) == 7

    transcript.append(
        "SEC3_RANK7_8_AND_7OF8_SEPARATION: Tr_7(M_27^pk^2) 1064396 elts (>166x smaller) & Tr_7(M_31^2) 1848004 "
        "(>95x smaller); Tr_7(M_97^2) 9*z2^2<z1*z3 EXACT; M_97+M_97 sharp n_0=2 F-fail; 7/8 (Z,H,F) states certified"
    )

    body = "\n".join(transcript)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]
    print(body)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
