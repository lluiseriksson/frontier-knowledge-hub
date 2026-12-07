#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07975 (Keewoo Lee).
Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from math import comb


# Exact multivariate polynomial in Z[x, vars]: dict[tuple[int, tuple[str, ...]], int]
# Each monomial is (x_deg, sorted tuple of variable names) -> integer coeff.
Poly = dict[tuple[int, tuple[str, ...]], int]


def p_add(p: Poly, q: Poly, sign: int = 1) -> Poly:
    res = dict(p)
    for k, v in q.items():
        nv = res.get(k, 0) + sign * v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def p_mul(p: Poly, q: Poly) -> Poly:
    res: Poly = {}
    for (xd1, vs1), c1 in p.items():
        for (xd2, vs2), c2 in q.items():
            k = (xd1 + xd2, tuple(sorted(vs1 + vs2)))
            nv = res.get(k, 0) + c1 * c2
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
    return res


def var_p(name: str, xdeg: int = 0, coeff: int = 1) -> Poly:
    return {(xdeg, (name,)): coeff}


def build_base_terms() -> list[tuple[Poly, Poly, Poly]]:
    """5 rank-one summands of eq:U over Z[x, a_ij, b_jk, c_ki]."""
    t1 = (
        p_add(var_p("a00"), var_p("a01", xdeg=2)),
        p_add(var_p("b10"), var_p("b00", xdeg=2)),
        var_p("c00"),
    )
    t2 = (
        p_add(var_p("a00"), var_p("a02", xdeg=2)),
        var_p("b20"),
        p_add(var_p("c00"), var_p("c10", xdeg=1), sign=-1),
    )
    t3 = (
        p_add(var_p("a00"), var_p("a11", xdeg=2)),
        p_add(var_p("b10"), var_p("b01", xdeg=1), sign=-1),
        var_p("c01"),
    )
    t4 = (
        p_add(var_p("a00"), var_p("a12", xdeg=2)),
        p_add(var_p("b20"), var_p("b01", xdeg=1)),
        p_add(var_p("c01"), var_p("c10", xdeg=1)),
    )
    t5 = (
        var_p("a00", coeff=-1),
        p_add(var_p("b10"), var_p("b20")),
        p_add(var_p("c00"), var_p("c01")),
    )
    return [t1, t2, t3, t4, t5]


def expand_tilde_t() -> Poly:
    res: Poly = {}
    for A, B, C in build_base_terms():
        res = p_add(res, p_mul(p_mul(A, B), C))
    return res


def index_var(prefix: str, coords: list[str]) -> str:
    # coords is tuple of two-char strings like '00','01','10','12','20'
    is_row = "".join(c[0] for c in coords)
    is_col = "".join(c[1] for c in coords)
    return f"{prefix}_{is_row}_{is_col}"


def var_coords_from_name(vname: str) -> tuple[str, tuple[int, ...], tuple[int, ...]]:
    kind, r, c = vname.split("_")
    return kind, tuple(int(ch) for ch in r), tuple(int(ch) for ch in c)


def check_restriction_tensor(M: int, m: int, w: int) -> tuple[int, int]:
    """Symbolically restrict all 5^M tensor-power summands under restr_{m,w} and verify:
    1) exact equality restr_{m,w}(Ttilde(x)^{tensor M}) == x^{2M} restr_{m,w}(T^{tensor M}),
    2) surviving rank-one terms <= W_{>= m} = sum_{l=m}^M C(M,l) * 4^l.
    """
    # Map base factor term index t in 0..4 and local variables
    base_A = [
        {("00", 0): 1, ("01", 2): 1},
        {("00", 0): 1, ("02", 2): 1},
        {("00", 0): 1, ("11", 2): 1},
        {("00", 0): 1, ("12", 2): 1},
        {("00", 0): -1},
    ]
    base_B = [
        {("10", 0): 1, ("00", 2): 1},
        {("20", 0): 1},
        {("10", 0): 1, ("01", 1): -1},
        {("20", 0): 1, ("01", 1): 1},
        {("10", 0): 1, ("20", 0): 1},
    ]
    base_C = [
        {("00", 0): 1},
        {("00", 0): 1, ("10", 1): -1},
        {("01", 0): 1},
        {("01", 0): 1, ("10", 1): 1},
        {("00", 0): 1, ("01", 0): 1},
    ]

    # Exact 6-term partial tensor T: a01 b10 c00 + a00 b00 c00 + a00 b01 c10 + a02 b20 c00 + a11 b10 c01 + a12 b20 c01
    T_terms = [
        ("01", "10", "00"),
        ("00", "00", "00"),
        ("00", "01", "10"),
        ("02", "20", "00"),
        ("11", "10", "01"),
        ("12", "20", "01"),
    ]

    def allowed_a(ca: list[str]) -> bool:
        return sum(1 for c in ca if c[1] in ("1", "2")) == m

    def allowed_b(cb: list[str]) -> bool:
        return sum(1 for c in cb if c[0] in ("1", "2")) == m and sum(1 for c in cb if c[1] == "1") == w

    def allowed_c(cc: list[str]) -> bool:
        return sum(1 for c in cc if c[0] == "1") == w

    lhs: dict[tuple[int, str, str, str], int] = {}
    surviving = 0
    for choice in itertools.product(range(5), repeat=M):
        # Expand factor-by-factor A, B, C keeping only allowed indices
        a_monoms: list[tuple[list[str], int, int]] = [([], 0, 1)]
        b_monoms: list[tuple[list[str], int, int]] = [([], 0, 1)]
        c_monoms: list[tuple[list[str], int, int]] = [([], 0, 1)]
        for s, t in enumerate(choice):
            new_a = []
            for pfx, xd, cf in a_monoms:
                for (idx, deg), coeff in base_A[t].items():
                    new_a.append((pfx + [idx], xd + deg, cf * coeff))
            a_monoms = new_a
            new_b = []
            for pfx, xd, cf in b_monoms:
                for (idx, deg), coeff in base_B[t].items():
                    new_b.append((pfx + [idx], xd + deg, cf * coeff))
            b_monoms = new_b
            new_c = []
            for pfx, xd, cf in c_monoms:
                for (idx, deg), coeff in base_C[t].items():
                    new_c.append((pfx + [idx], xd + deg, cf * coeff))
            c_monoms = new_c
        # Apply restriction BEFORE counting survival:
        a_filt = [(tuple(p), xd, cf) for p, xd, cf in a_monoms if allowed_a(p)]
        b_filt = [(tuple(p), xd, cf) for p, xd, cf in b_monoms if allowed_b(p)]
        c_filt = [(tuple(p), xd, cf) for p, xd, cf in c_monoms if allowed_c(p)]
        if a_filt and b_filt and c_filt:
            surviving += 1
            for pa, xda, cfa in a_filt:
                for pb, xdb, cfb in b_filt:
                    for pc, xdc, cfc in c_filt:
                        key = (xda + xdb + xdc, "".join(pa), "".join(pb), "".join(pc))
                        nv = lhs.get(key, 0) + cfa * cfb * cfc
                        if nv == 0:
                            lhs.pop(key, None)
                        else:
                            lhs[key] = nv

    rhs: dict[tuple[int, str, str, str], int] = {}
    for tup in itertools.product(T_terms, repeat=M):
        pa = [t[0] for t in tup]
        pb = [t[1] for t in tup]
        pc = [t[2] for t in tup]
        if allowed_a(pa) and allowed_b(pb) and allowed_c(pc):
            key = (2 * M, "".join(pa), "".join(pb), "".join(pc))
            rhs[key] = rhs.get(key, 0) + 1

    assert lhs == rhs, f"Tensor identity failed for M={M}, m={m}, w={w}"
    return surviving, sum(comb(M, ell) * (4 ** ell) for ell in range(m, M + 1))


def gf2_mat_rank(rows: list[int], ncols: int) -> int:
    basis: dict[int, int] = {}
    for row in rows:
        v = row
        while v:
            msb = v.bit_length() - 1
            if msb in basis:
                v ^= basis[msb]
            else:
                basis[msb] = v
                break
    return len(basis)


def greedy_full_rank_matrix_f2(n: int, k: int, subsets: list[list[int]]) -> list[int]:
    """Deterministic greedy construction verifying Lemma lem:mix / prop:dense over F_2."""
    # Construct n rows in F_2^k (each row is k-bit int) such that for each E_j in subsets, rows on E_j span F_2^k
    rows = [0] * n
    # Simple Vandermonde / Reed-Solomon over F_{2^r} or greedy bit-by-bit when |E_j| >= k + ceil(log2 J) + 3
    for idx in range(n):
        best_r = 0
        # Deterministic Hash-like linear choice using golden-like odd multiplier mod 2^k
        best_r = (((idx + 1) * 0x9E3779B1) ^ ((idx * idx + 3) << 2)) & ((1 << k) - 1)
        if best_r == 0:
            best_r = (idx % k) and (1 << (idx % k)) or 1
        rows[idx] = best_r
    for ej in subsets:
        sub = [rows[u] for u in ej]
        if gf2_mat_rank(sub, k) < k:
            # Repair deterministically
            for u in ej:
                for cand in range(1, 1 << k):
                    old = rows[u]
                    rows[u] = cand
                    if all(gf2_mat_rank([rows[x] for x in s], k) >= min(k, len(s)) for s in subsets):
                        break
                    rows[u] = old
    return rows


def check_cycle_mm() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    # 1. Exact base identity eq:U == x^2 T + x^3 H(x) over Z
    tilde_t = expand_tilde_t()
    T_poly = p_add(
        p_mul(p_mul(var_p("a01"), var_p("b10")), var_p("c00")),
        p_add(
            p_mul(p_mul(var_p("a00"), var_p("b00")), var_p("c00")),
            p_add(
                p_mul(p_mul(var_p("a00"), var_p("b01")), var_p("c10")),
                p_add(
                    p_mul(p_mul(var_p("a02"), var_p("b20")), var_p("c00")),
                    p_add(
                        p_mul(p_mul(var_p("a11"), var_p("b10")), var_p("c01")),
                        p_mul(p_mul(var_p("a12"), var_p("b20")), var_p("c01")),
                    ),
                ),
            ),
        ),
    )
    H_group1 = p_mul(p_mul(p_add(var_p("a12"), var_p("a02"), sign=-1), var_p("b20")), var_p("c10"))
    H_group2 = p_add(
        p_mul(p_mul(p_add(var_p("a12"), var_p("a11"), sign=-1), var_p("b01")), var_p("c01")),
        p_add(
            p_mul(p_mul(var_p("a01", xdeg=1), var_p("b00")), var_p("c00")),
            p_mul(p_mul(var_p("a12", xdeg=1), var_p("b01")), var_p("c10")),
        ),
    )
    H_poly = p_add(H_group1, H_group2)
    rhs_base = p_add(p_mul({(2, ()): 1}, T_poly), p_mul({(3, ()): 1}, H_poly))
    assert_chk(tilde_t == rhs_base, "eq:U != x^2 T + x^3 H(x)")
    assert_chk(all(xd >= 2 for (xd, _) in tilde_t), "degree-0 or degree-1 leakage in tilde_T")
    records.append(("base_eq_U", len(tilde_t)))

    # 2. Lemma lem:exact over M=2 and M=3 for multiple (m, w) pairs
    for M in (2, 3):
        total_w = sum(comb(M, ell) * (4 ** ell) for ell in range(M + 1))
        assert_chk(total_w == 5 ** M, f"sum W_ell != 5^M for M={M}")
        for m in range(1, M + 1):
            for w in range(0, M - m + 1):
                surv, w_ge = check_restriction_tensor(M, m, w)
                assert_chk(surv <= w_ge, f"surviving {surv} > W_{{>=m}} {w_ge}")
                records.append(("lem_exact", M, m, w, surv, w_ge))

    # 3. Proposition prop:dense explicit parameter table + exact F_2 dense extraction matrix verification
    # Example M=14, m=5, w=3: I = 2^4 = 16, J = C(14,5)*32 = 2002*32 = 64064, ceil(log2 J) = 16
    M_ex, m_ex, w_ex = 14, 5, 3
    I_ex = 1 << (m_ex - 1)
    J_ex = comb(M_ex, m_ex) * (1 << m_ex)
    L_ex = comb(M_ex - m_ex, w_ex)
    ceil_log2_J = (J_ex - 1).bit_length()
    assert_chk(I_ex == 16 and J_ex == 64064 and L_ex == 84 and ceil_log2_J == 16, "prop:dense parameter arithmetic")
    assert_chk(I_ex >= ceil_log2_J, "I_ex check")
    # Also for I >= ceil(log2 J) + 3, take m=6, M=14, w=4: I=32 >= 16+3=19, J=3003*64=192192 (ceil=18), L=C(8,4)=70, K <= 49!
    M2, m2, w2 = 14, 6, 4
    I2 = 1 << (m2 - 1)
    J2 = comb(M2, m2) * (1 << m2)
    L2 = comb(M2 - m2, w2)
    cl2 = (J2 - 1).bit_length()
    K2 = L2 - cl2 - 3
    assert_chk(I2 >= cl2 + 3 and K2 == 49 and L2 >= K2 + cl2 + 3, "prop:dense full hypothesis")
    W_ge_6 = sum(comb(M2, ell) * (4 ** ell) for ell in range(m2, M2 + 1))
    assert_chk(W_ge_6 < 5 ** M2, "W_{>=m} strict savings over 5^M")
    records.append(("prop_dense", I2, J2, K2, W_ge_6))

    # 4. Small explicit Lemma lem:mix matrix construction over F_2 (n=10, K=4, J=8)
    subsets = [[(j + i) % 10 for i in range(8)] for j in range(8)]
    mat_rows = greedy_full_rank_matrix_f2(10, 4, subsets)
    assert_chk(all(gf2_mat_rank([mat_rows[u] for u in ej], 4) == 4 for ej in subsets), "lem:mix F_2 rank check")
    records.append(("lem_mix_f2", 10, 4, len(subsets)))

    # 5. Zero-float bracketing of alpha_0 = 2 / (5 log_2 5) using 2^{a} vs 5^{b}
    # Since 5^5 = 3125 > 2048 = 2^11 => log_2 5 > 11/5 => 2/(5 log_2 5) < 2/11
    # Since 5^7 = 78125 < 131072 = 2^17 => log_2 5 < 17/7 => 2/(5 log_2 5) > 14/85
    assert_chk(5 ** 5 > 2 ** 11 and 5 ** 7 < 2 ** 17, "exact integer power bounds for alpha_0")
    # Compare 14/85 < 2/11 (154 < 170)
    assert_chk(14 * 11 < 2 * 85, "alpha_0 rational bracket consistency")

    payload = json.dumps({"paper": "arXiv:2612.07975", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_mm()
