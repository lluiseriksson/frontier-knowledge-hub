#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.07480
(Christian Kaspers, Alexandr Polujan, Francisco-Javier Soto, Alexander Pott, Domingo Gomez-Perez, Vishnupriya Anupindi).
Nonvanishing flats of Boolean functions and higher-order sum-freedom.
"""
from __future__ import annotations

import hashlib
import itertools
import json


def qbinom2(n: int, k: int) -> int:
    """Exact Gaussian 2-binomial coefficient C(n, k)_2 = prod_{i=0}^{k-1} (2^{n-i}-1)/(2^{k-i}-1)."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    num = 1
    den = 1
    for i in range(k):
        num *= (1 << (n - i)) - 1
        den *= (1 << (k - i)) - 1
    assert num % den == 0
    return num // den


def linear_subspaces_f2(n: int, k: int) -> list[tuple[int, ...]]:
    """Enumerate all C(n, k)_2 distinct k-dimensional linear subspaces of F_2^n as sorted element tuples."""
    if k == 0:
        return [(0,)]
    subs: set[tuple[int, ...]] = set()
    # Enumerate k linearly independent vectors via full-rank rref basis representation
    # Wait: generate all distinct k-subspaces for n <= 5 cleanly via RREF basis rows!
    def gen_rref(row: int, pivot_cols: list[int], mat: list[int]):
        if len(mat) == k:
            # Span of mat
            elems = [0]
            for vec in mat:
                elems += [e ^ vec for e in elems]
            subs.add(tuple(sorted(elems)))
            return
        start_p = (pivot_cols[-1] + 1) if pivot_cols else 0
        rem_rows = k - len(mat)
        for p in range(start_p, n - rem_rows + 1):
            # In RREF, column p is 1 ONLY in this row (earlier rows have 0 at col p, later rows have 0 at col p)
            # Earlier rows already have arbitrary bits AFTER p? Easier: enumerate all matrices with row p having bit (n-1-p) or bit p as pivot, and all higher pivots 0
            # Bits allowed to vary freely in row: any col > p NOT already chosen? Actually we pick pivot_cols first, then free bits after all pivots in earlier rows!
            gen_rref(row + 1, pivot_cols + [p], mat + [1 << p])

    # Cleaner: choose k pivot columns first, then fill free entries above/right of pivots!
    for pivs in itertools.combinations(range(n), k):
        piv_set = set(pivs)
        # In RREF, row r has pivot pivs[r], 0 below/left of pivs[r], and 0 at all OTHER pivs!
        free_slots = [(r, c) for r in range(k) for c in range(pivs[r] + 1, n) if c not in piv_set]
        for vals in itertools.product((0, 1), repeat=len(free_slots)):
            mat = [1 << pivs[r] for r in range(k)]
            for (r, c), v in zip(free_slots, vals):
                if v:
                    mat[r] |= 1 << c
            elems = [0]
            for vec in mat:
                elems += [e ^ vec for e in elems]
            subs.add(tuple(sorted(elems)))
    out = sorted(subs)
    assert len(out) == qbinom2(n, k)
    return out


def affine_k_flats_f2(n: int, k: int) -> list[tuple[int, ...]]:
    """All 2^{n-k} * C(n, k)_2 affine k-flats of F_2^n."""
    subs = linear_subspaces_f2(n, k)
    flats: set[tuple[int, ...]] = set()
    for U in subs:
        U_set = set(U)
        visited = set()
        for a in range(1 << n):
            if a in visited:
                continue
            flat = tuple(sorted(a ^ u for u in U))
            visited.update(flat)
            flats.add(flat)
    out = sorted(flats)
    assert len(out) == (1 << (n - k)) * qbinom2(n, k)
    return out


def gf2_ext_mul(a: int, b: int, irr: int, n: int) -> int:
    res = 0
    x, y = a, b
    while y:
        if y & 1:
            res ^= x
        y >>= 1
        x <<= 1
        if (x >> n) & 1:
            x ^= irr
    return res & ((1 << n) - 1)


def gf2_ext_pow(a: int, e: int, irr: int, n: int) -> int:
    res = 1
    cur = a
    p = e
    while p:
        if p & 1:
            res = gf2_ext_mul(res, cur, irr, n)
        cur = gf2_ext_mul(cur, cur, irr, n)
        p >>= 1
    return res


def count_nonvanishing(table: list[int], flats: list[tuple[int, ...]]) -> int:
    cnt = 0
    for fl in flats:
        s = 0
        for x in fl:
            s ^= table[x]
        if s != 0:
            cnt += 1
    return cnt


def mobius_anf_deg(table: list[int], n: int) -> int:
    """Exact algebraic degree over F_2 via Mobius transform on Boolean cube."""
    anf = list(table)
    for bit in range(n):
        step = 1 << bit
        for i in range(1 << n):
            if i & step:
                anf[i] ^= anf[i ^ step]
    max_d = 0
    for mask, val in enumerate(anf):
        if val != 0:
            d = mask.bit_count()
            if d > max_d:
                max_d = d
    return max_d


def check_cycle_nonvanishing() -> dict:
    checks = 0
    records = []

    def assert_chk(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, msg
        checks += 1

    # 1. Exact Gaussian q-binomial & affine k-flat counts |A_k| = 2^{n-k} C(n,k)_2 for n=3, 4, 5
    for n in (3, 4, 5):
        for k in range(1, n + 1):
            flats = affine_k_flats_f2(n, k)
            assert_chk(len(flats) == (1 << (n - k)) * qbinom2(n, k), f"|A_{k}| mismatch for n={n}")
        records.append(("flats_n", n, [qbinom2(n, k) for k in range(1, n + 1)]))

    # 2. Proposition prop:algebraic_degree_subspace_sums & Corollary cor:add_smaller_degree (n=4, k=3):
    n4 = 4
    flats4_3 = affine_k_flats_f2(4, 3)
    flats4_2 = affine_k_flats_f2(4, 2)
    # deg < 3 Boolean function: f(x) = x0*x1 + x2*x3 + x0 + 1 -> zero on ALL 3-flats!
    f_deg2 = [(((x & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)) ^ (x & 1) ^ 1) for x in range(16)]
    assert_chk(mobius_anf_deg(f_deg2, 4) == 2, "expected alg deg 2")
    assert_chk(count_nonvanishing(f_deg2, flats4_3) == 0, "prop:algebraic_degree_subspace_sums(1) violated")

    # deg == 3 Boolean function: f3(x) = x0*x1*x2 + x1*x2*x3
    f_deg3 = [((((x & 1) & ((x >> 1) & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & ((x >> 2) & 1) & ((x >> 3) & 1)))) for x in range(16)]
    nu3 = count_nonvanishing(f_deg3, flats4_3)
    # Add smaller degree G (deg <= 2) -> nonvanishing 3-flat count MUST remain invariant!
    f_sum = [a ^ b for a, b in zip(f_deg3, f_deg2)]
    assert_chk(count_nonvanishing(f_sum, flats4_3) == nu3, "cor:add_smaller_degree failed")
    # Also check k=3 single monomial g(x) = x0*x1*x2 on F_2^4: vanishes on half the 3-flats? Wait: it equals sum over U_3 -> all U_3 subspaces containing e_3 give 0, check nu!
    records.append(("cor_add_smaller_degree", nu3, len(flats4_3)))

    # 3. Theorem prop:codes_vanishing-flats (Reed-Muller characterization) & APN == 2nd-order sum-free!
    # Check x^3 on F_{2^4} (irr = x^4 + x + 1 = 0b10011 = 19) and F_{2^5} (irr = x^5 + x^2 + 1 = 0b100101 = 37):
    f16_x3 = [gf2_ext_pow(x, 3, 19, 4) for x in range(16)]
    nu_16_x3 = count_nonvanishing(f16_x3, flats4_2)
    assert_chk(nu_16_x3 == len(flats4_2), f"APN x^3 over F_16 must have ALL {len(flats4_2)} 2-flats nonvanishing, got {nu_16_x3}")
    # Check non-APN x^7 over F_{2^4} has vanishing 2-flats:
    f16_x7 = [gf2_ext_pow(x, 7, 19, 4) for x in range(16)]
    nu_16_x7 = count_nonvanishing(f16_x7, flats4_2)
    assert_chk(nu_16_x7 < len(flats4_2), "x^7 over F_16 should have vanishing 2-flats")

    # Check F_{2^5}: x^3 (APN) vs x^7 (3rd-order sum-free check over 3-flats of F_2^5!)
    flats5_2 = affine_k_flats_f2(5, 2)
    flats5_3 = affine_k_flats_f2(5, 3)
    f32_x3 = [gf2_ext_pow(x, 3, 37, 5) for x in range(32)]
    f32_x7 = [gf2_ext_pow(x, 7, 37, 5) for x in range(32)]
    assert_chk(count_nonvanishing(f32_x3, flats5_2) == len(flats5_2), "x^3 over F_32 is 2nd-order sum-free")
    # Also note x^3 has alg deg 2, so on 3-flats it has ZERO nonvanishing 3-flats!
    assert_chk(count_nonvanishing(f32_x3, flats5_3) == 0, "deg-2 F must vanish on all 3-flats")
    # Meanwhile x^7 = x^{1+2+4} (alg deg 3): test how many 3-flats are nonvanishing vs total 620 3-flats:
    nu_32_x7_3 = count_nonvanishing(f32_x7, flats5_3)
    assert_chk(nu_32_x7_3 == len(flats5_3), f"x^7 over F_32 must be 3rd-order sum-free ({len(flats5_3)} 3-flats), got {nu_32_x7_3}")
    records.append(("F32_x3_x7", len(flats5_2), len(flats5_3), nu_32_x7_3))

    # 4. Verify C_{F,k} weight-2^k codeword bijection on F_2^4 for f_deg3 (k=3, 2^3=8):
    # Linear space of 0-1 functions on F_2^4 with <f_deg3, g> = 0 inside RM(4-3, 4) = RM(1, 4):
    # Affine functions on F_2^4 have 32 elements: a0 + a1 x0 + a2 x1 + a3 x2 + a4 x3; those in C_{F,3} have odd weight? No, wait: nonconstant affine function IS indicator of a 3-flat (weight 8)!
    affine_indicators = []
    for mask in range(16):
        if mask == 0:
            continue
        for c in (0, 1):
            ind = [c ^ ((x & mask).bit_count() & 1) for x in range(16)]
            affine_indicators.append(tuple(ind))
    # Remove duplicate indicators? Each hyperplane a^T x = c has weight 8, pairs (mask,0)/(mask,1) are complements, 30 distinct hyperplanes!
    assert_chk(len(set(affine_indicators)) == 30 and len(flats4_3) == 30, "RM(1,4) weight-8 == 30 3-flats")
    vanishing_rm = sum(
        1 for ind in set(affine_indicators)
        if sum((f_deg3[i] * ind[i]) for i in range(16)) % 2 == 0
    )
    assert_chk(vanishing_rm == len(flats4_3) - nu3, "prop:codes_vanishing-flats weight-2^k codeword mismatch")

    payload = json.dumps({"paper": "arXiv:2612.07480", "checks": checks, "records": records}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return {"checks": checks, "cert_sha": cert_sha}


if __name__ == "__main__":
    check_cycle_nonvanishing()
