#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact verifier for arXiv:2612.07668
(Lukas Kolsch: A new family of abelian difference sets disproving the multiplier conjecture).
"""

from __future__ import annotations

import hashlib
import json
import math
from collections import Counter

PASSED = 0
DIGEST_ITEMS: list[tuple[str, object]] = []


def chk(name: str, cond: bool, val: object = True) -> None:
    global PASSED
    if not cond:
        raise AssertionError(f"CHECK FAILED: {name} -> {val!r}")
    PASSED += 1
    DIGEST_ITEMS.append((name, val))


def build_gf256_rds() -> list[int]:
    """Build classical cyclic relative difference set R in C_255 using F_{256}/F_{16} trace over F_2.
    Primitive polynomial x^8 + x^4 + x^3 + x^2 + 1 (0x11d) over GF(2).
    """
    poly = 0x11D
    pows = [1] * 255
    cur = 1
    for i in range(1, 255):
        cur <<= 1
        if cur & 0x100:
            cur ^= poly
        pows[i] = cur
    chk("gf256_primitive_order_255", len(set(pows)) == 255 and ((cur << 1) ^ (poly if (cur << 1) & 0x100 else 0)) == 1, True)

    # Tr_{F_{256}/F_{16}}(x) = x + x^16
    def gf_mul(a: int, b: int) -> int:
        res = 0
        for _ in range(8):
            if b & 1:
                res ^= a
            b >>= 1
            hi = a & 0x80
            a = (a << 1) & 0xFF
            if hi:
                a ^= 0x1D
        return res

    def gf_pow16(x: int) -> int:
        res = x
        for _ in range(4):
            res = gf_mul(res, res)
        return res

    R = [i for i in range(255) if (pows[i] ^ gf_pow16(pows[i])) == 1]
    chk("rds_size_K16", len(R) == 16, len(R))
    # Verify Eq. eq:tracecounts: M=17, forbidden subgroup 17*C_255 has 0 counts, all other diffs occur K/Q = 1 time!
    diffs = Counter((a - b) % 255 for a in R for b in R if a != b)
    for s in range(1, 255):
        exp = 0 if (s % 17 == 0) else 1
        chk(f"rds_diff_count_s{s}", diffs.get(s, 0) == exp, diffs.get(s, 0))
    return R


def verify_kolsch_counterexample_family() -> None:
    """Construct the concrete (v=765, k=192, lambda=48, n=144) Kolsch difference set D in F_3^2 x C_85
    and exhaustively verify:
    1) Every nonzero element of F_3^2 x C_85 has EXACTLY lambda = 48 difference representations in D^2.
    2) ell = 2 divides n = 144 and gcd(2, 765) = 1, yet 2*D is NOT a translate of D (s = 2 != 1 mod 5)!
    """
    R = build_gf256_rds()
    p, r, m = 3, 2, 2
    t = 1 + p       # 4
    Q = t * t       # 16
    M = 1 + Q       # 17
    C_ord = (t + 1) * M  # 5 * 17 = 85

    # Lemma lem:offsets verification: for a in C_255 not divisible by 17:
    # mod 85 difference a != 0 (mod 17) occurs (t-1)*K/Q = 3 times in R^2, and each b mod 3 occurs 1 time!
    for a in (1, 2, 5, 18, 34):
        if a % 17 == 0:
            continue
        pairs_a = [(i, j) for i in R for j in R if (i - j) % C_ord == a]
        chk(f"lem_offsets_total_a{a}", len(pairs_a) == (t - 1) * 16 // Q == 3, len(pairs_a))
        mod3_counts = Counter((i - j) % 3 for i, j in pairs_a)
        chk(f"lem_offsets_mod3_a{a}", all(mod3_counts[b] == 1 for b in (0, 1, 2)), dict(mod3_counts))

    # Build explicit Kolsch difference set D in F_3^2 x C_85:
    # Linear forms f_1..f_4: (x0, x1) -> x0, x1, x0+x1, x0+2*x1 mod 3
    def lin(j: int, x0: int, x1: int) -> int:
        if j == 1:
            return x0 % 3
        if j == 2:
            return x1 % 3
        if j == 3:
            return (x0 + x1) % 3
        return (x0 + 2 * x1) % 3

    D: set[tuple[int, int, int]] = set()
    for i in R:
        for j in (1, 2, 3, 4):
            for x0 in (0, 1, 2):
                for x1 in (0, 1, 2):
                    if lin(j, x0, x1) == (i % 3):
                        D.add((x0, x1, (i + j * M) % C_ord))

    v = 9 * C_ord  # 765
    k = 3 * 4 * 16 # 192
    lam = 3 * (4 - 3) * 16  # 48
    n = k - lam    # 144
    chk("kolsch_size_k192", len(D) == k, len(D))
    chk("kolsch_design_identity", k * (k - 1) == lam * (v - 1), (k * (k - 1), lam * (v - 1)))

    # Compute exact difference table of D in F_3^2 x C_85 via frequency convolution of D (765 elements!)
    D_list = sorted(D)
    diff_table: Counter[tuple[int, int, int]] = Counter()
    for a0, a1, ac in D_list:
        for b0, b1, bc in D_list:
            diff_table[((a0 - b0) % 3, (a1 - b1) % 3, (ac - bc) % C_ord)] += 1

    chk("kolsch_origin_count_k", diff_table[(0, 0, 0)] == k, diff_table[(0, 0, 0)])
    bad_diffs = [(g, c) for g, c in diff_table.items() if g != (0, 0, 0) and c != lam]
    chk("kolsch_exact_difference_set_all_764", len(diff_table) == v and not bad_diffs, bad_diffs[:5])

    # Theorem thm:counterexample: prime ell = 2 divides n = 144, gcd(2, 765) = 1, yet 2*D is NOT a translate of D!
    chk("kolsch_ell2_divides_n_coprime_v", n % 2 == 0 and math.gcd(2, v) == 1, (n, v))
    D2 = {(2 * x0 % 3, 2 * x1 % 3, 2 * c % C_ord) for x0, x1, c in D}
    is_translate_2 = any({((x0 + g0) % 3, (x1 + g1) % 3, (c + gc) % C_ord) for x0, x1, c in D} == D2
                         for g0 in (0, 1, 2) for g1 in (0, 1, 2) for gc in range(C_ord))
    chk("kolsch_ell2_NOT_multiplier_disproves_conjecture", not is_translate_2, True)

    # By contrast check Theorem thm:mult condition s === 1 (mod 5): e.g. 16 = 2^4 === 1 (mod 5) (since 16 === 1 mod 5): test s = 16!
    D16 = {(16 * x0 % 3, 16 * x1 % 3, 16 * c % C_ord) for x0, x1, c in D}
    is_translate_16 = any({((x0 + g0) % 3, (x1 + g1) % 3, (c + gc) % C_ord) for x0, x1, c in D} == D16
                          for g0 in (0, 1, 2) for g1 in (0, 1, 2) for gc in range(C_ord))
    chk("kolsch_s16_is_multiplier", is_translate_16, True)

    # Verify parameter comparison Thm thm:outside-classical-families for first few family members
    for r_par in (2, 3):
        t_p = (3 ** r_par - 1) // 2
        Q_p = t_p * t_p
        M_p = 1 + Q_p
        K_p = Q_p
        v_p = (3 ** r_par) * (t_p + 1) * M_p
        k_p = (3 ** (r_par - 1)) * t_p * K_p
        lam_p = (3 ** (r_par - 1)) * (t_p - 3 ** (r_par - 1)) * K_p
        n_p = k_p - lam_p
        chk(f"kolsch_param_rel_r{r_par}", k_p * (k_p - 1) == lam_p * (v_p - 1) and n_p == (3 ** (2 * r_par - 2)) * K_p, (v_p, k_p, lam_p))


def main() -> None:
    verify_kolsch_counterexample_family()

    payload = json.dumps(
        [(k, repr(v)) for k, v in DIGEST_ITEMS],
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    cert_sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS_PASSED={PASSED}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
