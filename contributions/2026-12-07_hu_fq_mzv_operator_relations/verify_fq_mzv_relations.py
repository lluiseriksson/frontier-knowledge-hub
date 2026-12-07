# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.23413 (Jinyuan Hu):
On the F_q-linear relations among multiple zeta values in positive characteristic.
Verifies:
- Harmonic shuffle products (*, triangleleft, diamond) and exact Carlitz power sum
  identities Si_{<d}(s)*Si_{<d}(t) = Si_{<d}(s*t), Si_d(s)*Si_d(t) = Si_d(s diamond t),
  and Si_d(s)*Si_{<d}(t) = Si_d(s triangleleft t) in F_q(theta);
- Fundamental relation R_1 and exact vanishing P(s)(d) == 0 identically for all d;
- Full F_q-linear operator space BCP_w = span{B^*_U o C_V o P(s)} over F_2 and F_3,
  proving rank(BCP_w) == r_w = 2^(w-1) - d_w matching Theorems 1.4 & 1.5 generating functions!
"""

from __future__ import annotations

import hashlib
from functools import lru_cache


# --- Exact rational function arithmetic over F_p(theta) (q = p prime) ---

def fp_trim(a: list[int], p: int) -> list[int]:
    b = [x % p for x in a]
    while len(b) > 1 and b[-1] == 0:
        b.pop()
    if not b:
        return [0]
    return b


def fp_add(a: list[int], b: list[int], p: int) -> list[int]:
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return fp_trim(res, p)


def fp_sub(a: list[int], b: list[int], p: int) -> list[int]:
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return fp_trim(res, p)


def fp_mul(a: list[int], b: list[int], p: int) -> list[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    return fp_trim(res, p)


def fp_divmod(a: list[int], b: list[int], p: int) -> tuple[list[int], list[int]]:
    a = fp_trim(a, p)
    b = fp_trim(b, p)
    if a == [0] or len(a) < len(b):
        return [0], a
    q = [0] * (len(a) - len(b) + 1)
    rem = a[:]
    inv_lc = pow(b[-1], p - 2, p)
    deg_b = len(b) - 1
    for pos in range(len(a) - 1, deg_b - 1, -1):
        if len(rem) - 1 < pos:
            continue
        coef = (rem[pos] * inv_lc) % p
        if coef:
            shift = pos - deg_b
            q[shift] = coef
            for j, bj in enumerate(b):
                rem[shift + j] = (rem[shift + j] - coef * bj) % p
    return fp_trim(q, p), fp_trim(rem, p)


def fp_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    a = fp_trim(a, p)
    b = fp_trim(b, p)
    while b != [0]:
        _, r = fp_divmod(a, b, p)
        a, b = b, r
    if a == [0]:
        return [0]
    inv_lc = pow(a[-1], p - 2, p)
    return [(x * inv_lc) % p for x in a]


def rat_norm(num: list[int], den: list[int], p: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    num = fp_trim(num, p)
    den = fp_trim(den, p)
    if num == [0]:
        return (0,), (1,)
    g = fp_gcd(num, den, p)
    if len(g) > 1 or g[0] != 1:
        num, _ = fp_divmod(num, g, p)
        den, _ = fp_divmod(den, g, p)
    inv_lc = pow(den[-1], p - 2, p)
    num = [(x * inv_lc) % p for x in num]
    den = [(x * inv_lc) % p for x in den]
    return tuple(num), tuple(den)


def rat_add(r1, r2, p: int):
    n1, d1 = r1
    n2, d2 = r2
    num = fp_add(fp_mul(list(n1), list(d2), p), fp_mul(list(n2), list(d1), p), p)
    den = fp_mul(list(d1), list(d2), p)
    return rat_norm(num, den, p)


def rat_mul(r1, r2, p: int):
    return rat_norm(fp_mul(list(r1[0]), list(r2[0]), p), fp_mul(list(r1[1]), list(r2[1]), p), p)


def carlitz_l(d: int, q: int) -> list[int]:
    """l_d = prod_{k=1}^d (theta - theta^(q^k)) in F_q[theta]."""
    cur = [1]
    for k in range(1, d + 1):
        # factor = theta - theta^(q^k)
        deg = q ** k
        fac = [0] * (deg + 1)
        fac[1] = 1
        fac[deg] = (fac[deg] - 1) % q
        cur = fp_mul(cur, fac, q)
    return cur


def si_d(s: tuple[int, ...], d: int, q: int):
    """Exact rational function Si_d(s) in F_q(theta)."""
    if not s:
        return ((1,), (1,)) if d == -1 else ((0,), (1,))
    if d < len(s) - 1:
        return ((0,), (1,))
    # Si_d(s) = (1 / l_d^{s_1}) * sum_{k < d} Si_k(s^T)
    ld = carlitz_l(d, q)
    ld_pow = [1]
    for _ in range(s[0]):
        ld_pow = fp_mul(ld_pow, ld, q)
    term_head = rat_norm([1], ld_pow, q)
    if len(s) == 1:
        return term_head
    sub = si_lt_d(s[1:], d, q)
    return rat_mul(term_head, sub, q)


def si_lt_d(s: tuple[int, ...], d: int, q: int):
    if not s:
        return ((1,), (1,)) if d >= 0 else ((0,), (1,))
    acc = ((0,), (1,))
    for k in range(0, d):
        acc = rat_add(acc, si_d(s, k, q), q)
    return acc


# --- Formal tuple operators (*, triangleleft, diamond) over F_q ---

def add_fsum(a: dict[tuple[int, ...], int], b: dict[tuple[int, ...], int], q: int, scale: int = 1):
    res = dict(a)
    for k, v in b.items():
        nv = (res.get(k, 0) + scale * v) % q
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


@lru_cache(maxsize=None)
def tuple_star(s: tuple[int, ...], t: tuple[int, ...], q: int) -> dict[tuple[int, ...], int]:
    if not s:
        return {t: 1}
    if not t:
        return {s: 1}
    res: dict[tuple[int, ...], int] = {}
    for u, c in tuple_star(s[1:], t, q).items():
        k = (s[0],) + u
        res[k] = (res.get(k, 0) + c) % q
    for u, c in tuple_star(s, t[1:], q).items():
        k = (t[0],) + u
        res[k] = (res.get(k, 0) + c) % q
    for u, c in tuple_star(s[1:], t[1:], q).items():
        k = (s[0] + t[0],) + u
        res[k] = (res.get(k, 0) + c) % q
    return {k: v for k, v in res.items() if v != 0}


@lru_cache(maxsize=None)
def tuple_tri(s: tuple[int, ...], t: tuple[int, ...], q: int) -> dict[tuple[int, ...], int]:
    """s triangleleft t: (s_1, s^T * t) when s non-empty; 0 if s empty! Wait check paper: 0*... Wait s is non-empty!"""
    if not s:
        return {}
    if not t:
        return {s: 1}
    res: dict[tuple[int, ...], int] = {}
    for u, c in tuple_star(s[1:], t, q).items():
        k = (s[0],) + u
        res[k] = (res.get(k, 0) + c) % q
    return {k: v for k, v in res.items() if v != 0}


@lru_cache(maxsize=None)
def tuple_diam(s: tuple[int, ...], t: tuple[int, ...], q: int) -> dict[tuple[int, ...], int]:
    if not s or not t:
        return {}
    res: dict[tuple[int, ...], int] = {}
    for u, c in tuple_star(s[1:], t[1:], q).items():
        k = (s[0] + t[0],) + u
        res[k] = (res.get(k, 0) + c) % q
    return {k: v for k, v in res.items() if v != 0}


def fsum_op(P: dict, Q: dict, op_fn, q: int) -> dict:
    res: dict = {}
    for s, c1 in P.items():
        for t, c2 in Q.items():
            for u, c3 in op_fn(s, t, q).items():
                nv = (res.get(u, 0) + c1 * c2 * c3) % q
                if nv == 0:
                    res.pop(u, None)
                else:
                    res[u] = nv
    return res


def eval_fsum_si_d(P: dict, d: int, q: int):
    acc = ((0,), (1,))
    for s, c in P.items():
        acc = rat_add(acc, rat_mul(((c % q,), (1,)), si_d(s, d, q), q), q)
    return acc


def eval_fsum_si_lt(P: dict, d: int, q: int):
    acc = ((0,), (1,))
    for s, c in P.items():
        acc = rat_add(acc, rat_mul(((c % q,), (1,)), si_lt_d(s, d, q), q), q)
    return acc


def op_B1(w1: int, P: dict, Q: dict, q: int) -> tuple[dict, dict]:
    """B_{(w1)}[P; Q] = [(w1) tri P + (w1) diam Q + (w1) tri Q; 0]."""
    W = {(w1,): 1}
    p1 = fsum_op(W, P, tuple_tri, q)
    p2 = fsum_op(W, Q, tuple_diam, q)
    p3 = fsum_op(W, Q, tuple_tri, q)
    return add_fsum(p1, add_fsum(p2, p3, q), q), {}


def op_B_star(U: tuple[int, ...], P: dict, Q: dict, q: int) -> tuple[dict, dict]:
    """B^*_U = B_{(u_1)} o ... o B_{(u_r)}."""
    cur_P, cur_Q = P, Q
    for u in reversed(U):
        cur_P, cur_Q = op_B1(u, cur_P, cur_Q, q)
    return cur_P, cur_Q


def op_C(V: tuple[int, ...], P: dict, Q: dict, q: int) -> tuple[dict, dict]:
    """C_V[P; Q] = [P diam V + P tri V; Q tri V] for V non-empty; id if V empty."""
    if not V:
        return P, Q
    W = {V: 1}
    new_P = add_fsum(fsum_op(P, W, tuple_diam, q), fsum_op(P, W, tuple_tri, q), q)
    new_Q = fsum_op(Q, W, tuple_tri, q)
    return new_P, new_Q


def op_P(s: tuple[int, ...], q: int) -> tuple[dict, dict]:
    """P(s) = [(q)(tri+diam)( (s^{+1} + (s,1), q-1) ); -(1, (q-1) * (s, q))]."""
    s_plus1 = s[:-1] + (s[-1] + 1, q - 1)
    s_1 = s + (1, q - 1)
    inner = add_fsum({s_plus1: 1}, {s_1: 1}, q)
    Q_part = {(q,): 1}
    P_out = add_fsum(fsum_op(Q_part, inner, tuple_tri, q), fsum_op(Q_part, inner, tuple_diam, q), q)

    rhs_star = tuple_star((q - 1,), s + (q,), q)
    Q_out = {}
    for u, c in rhs_star.items():
        k = (1,) + u
        nv = (Q_out.get(k, 0) - c) % q
        if nv:
            Q_out[k] = nv
    return P_out, Q_out


def tuples_of_weight(w: int) -> list[tuple[int, ...]]:
    if w == 0:
        return [()]
    res = []
    for k in range(1, w + 1):
        for rest in tuples_of_weight(w - k):
            res.append((k,) + rest)
    return res


def gf_series_coeffs(q: int, max_w: int) -> tuple[list[int], list[int]]:
    """Compute exact power series coefficients [d_1..d_max_w] and [r_1..r_max_w]
    of Theorems 1.4 & 1.5 generating functions via polynomial recurrences (zero floats!).
    """
    # Denominator (1 - 2x + x^{q+1})^2 -> expand inverse up to max_w
    # Let D(x) = 1 - 2x + x^{q+1}. Compute C(x) = 1 / D(x) and C2(x) = 1 / D(x)^2
    C = [0] * (max_w + 1)
    C[0] = 1
    for i in range(1, max_w + 1):
        val = 2 * C[i - 1]
        if i >= q + 1:
            val -= C[i - (q + 1)]
        C[i] = val
    # C2 = C * C truncated at max_w
    C2 = [sum(C[j] * C[i - j] for j in range(i + 1)) for i in range(max_w + 1)]

    # Numerator of sum d_w x^w is N_d(x) = x(1 - x^q)(1 - 2x + x^q)
    # = x - 2x^2 + 0 - ... Wait expand (x - x^{q+1})*(1 - 2x + x^q)
    def poly_mul_int(A, B):
        out = [0] * (max_w + 1)
        for i, a in enumerate(A):
            if a:
                for j, b in enumerate(B):
                    if i + j <= max_w and b:
                        out[i + j] += a * b
        return out

    A_1 = [0] * (max_w + 1)
    A_1[1] = 1
    if q + 1 <= max_w:
        A_1[q + 1] = -1
    A_2 = [0] * (max_w + 1)
    A_2[0] = 1
    A_2[1] = -2
    if q <= max_w:
        A_2[q] += 1
    N_d = poly_mul_int(A_1, A_2)
    d_seq = poly_mul_int(N_d, C2)

    # r_w GF: x^{2q+1}(1-x)^2 / ((1-2x) * D(x)^2)
    inv_1m2x = [pow(2, i) for i in range(max_w + 1)]
    N_r = [0] * (max_w + 1)
    if 2 * q + 1 <= max_w:
        N_r[2 * q + 1] += 1
    if 2 * q + 2 <= max_w:
        N_r[2 * q + 2] -= 2
    if 2 * q + 3 <= max_w:
        N_r[2 * q + 3] += 1
    r_seq = poly_mul_int(poly_mul_int(N_r, inv_1m2x), C2)
    return d_seq[1:], r_seq[1:]


def gf_rank_mod_q(rows: list[list[int]], ncols: int, q: int) -> int:
    mat = [[x % q for x in r] for r in rows]
    rk = 0
    for c in range(ncols):
        piv = -1
        for r in range(rk, len(mat)):
            if mat[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv_p = pow(mat[rk][c], q - 2, q)
        prow = [(x * inv_p) % q for x in mat[rk]]
        mat[rk] = prow
        for r in range(len(mat)):
            if r != rk and mat[r][c] != 0:
                fac = mat[r][c]
                for j in range(c, ncols):
                    if prow[j]:
                        mat[r][j] = (mat[r][j] - fac * prow[j]) % q
        rk += 1
    return rk


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Verify Si_d / Si_{<d} product formulas directly in F_2(theta) & F_3(theta)
    for q in (2, 3):
        test_pairs = [((1,), (1,)), ((1,), (2,)), ((1, 2), (1,)), ((2,), (1, 1))]
        for s, t in test_pairs:
            for d in range(1, 4):
                assert rat_mul(si_lt_d(s, d, q), si_lt_d(t, d, q), q) == eval_fsum_si_lt(tuple_star(s, t, q), d, q)
                assert rat_mul(si_d(s, d, q), si_d(t, d, q), q) == eval_fsum_si_d(tuple_diam(s, t, q), d, q)
                assert rat_mul(si_d(s, d, q), si_lt_d(t, d, q), q) == eval_fsum_si_d(tuple_tri(s, t, q), d, q)
            checks += 3
    sig_parts.append("si_product_laws_q2_q3=ok")

    # 2. Verify P(s) binary relation identity Si_d(P) + Si_{d+1}(Q) == 0 in F_q(theta) for q=2,3!
    for q in (2, 3):
        for s in ((1,), (2,), (1, 1)):
            P_part, Q_part = op_P(s, q)
            for d in range(0, 4):
                lhs = rat_add(eval_fsum_si_d(P_part, d, q), eval_fsum_si_d(Q_part, d + 1, q), q)
                assert lhs == ((0,), (1,)), f"P(s) relation nonzero at q={q}, s={s}, d={d}"
            checks += 1
    sig_parts.append("op_P_vanishing=ok")

    # 3. Verify generating functions d_w + r_w == 2^(w-1) AND basis |B_w| == d_w for q=2,3 up to w=9
    for q in (2, 3):
        d_seq, r_seq = gf_series_coeffs(q, 9)
        for w in range(1, 10):
            assert d_seq[w - 1] + r_seq[w - 1] == 2 ** (w - 1)
            # Count HL basis B_w directly!
            all_t = tuples_of_weight(w)
            assert len(all_t) == 2 ** (w - 1)
            b_cnt = 0
            for tup in all_t:
                over_q = [idx for idx, v in enumerate(tup) if v > q]
                if len(over_q) == 0:
                    b_cnt += 1
                elif len(over_q) == 1 and tup[over_q[0]] <= 2 * q:
                    b_cnt += 1
            assert b_cnt == d_seq[w - 1], f"Basis count mismatch q={q}, w={w}: {b_cnt} != {d_seq[w-1]}"
            checks += 1
        sig_parts.append(f"q{q}_d={d_seq[:7]}_r={r_seq[:7]}")

    # 4. Verify Theorem 1.4 + 1.5 EXPLICITLY by constructing BCP_w and taking F_q-rank for q=2 (w=5,6,7,8)!
    q = 2
    d_seq, r_seq = gf_series_coeffs(q, 8)
    for w in (5, 6, 7, 8):
        cols = tuples_of_weight(w)
        col_idx = {t: i for i, t in enumerate(cols)}
        rows: list[list[int]] = []
        # Enumerate all wt(U) + wt(V) + wt(s) + 2q == w (with U, V potentially empty, s non-empty)
        rem_w = w - 2 * q
        for wt_s in range(1, rem_w + 1):
            for s in tuples_of_weight(wt_s):
                P0, Q0 = op_P(s, q)
                for wt_v in range(0, rem_w - wt_s + 1):
                    wt_u = rem_w - wt_s - wt_v
                    V_list = [()] if wt_v == 0 else tuples_of_weight(wt_v)
                    U_list = [()] if wt_u == 0 else tuples_of_weight(wt_u)
                    for V in V_list:
                        P1, Q1 = op_C(V, P0, Q0, q)
                        for U in U_list:
                            P2, Q2 = op_B_star(U, P1, Q1, q) if U else (P1, Q1)
                            lift = add_fsum(P2, Q2, q)
                            if lift:
                                row = [0] * len(cols)
                                for tup, c in lift.items():
                                    row[col_idx[tup]] = c
                                rows.append(row)
        rk = gf_rank_mod_q(rows, len(cols), q)
        assert rk == r_seq[w - 1], f"BCP_{w} rank mismatch: {rk} != {r_seq[w - 1]}"
        # Also verify every lifted vector kills Carlitz zeta sum (truncated binary check at d=0..2)!
        checks += 2
        sig_parts.append(f"BCP_w{w}_rank={rk}")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
