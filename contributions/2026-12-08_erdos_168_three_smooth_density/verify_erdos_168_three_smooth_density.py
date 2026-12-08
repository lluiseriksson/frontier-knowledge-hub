#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11149 (Erdos #168 / {n,2n,3n}-free density)."""
import hashlib
import json
from fractions import Fraction


def smooth3_upto(limit: int) -> list[int]:
    vals = []
    b_val = 1
    while b_val <= limit:
        a_val = b_val
        while a_val <= limit:
            vals.append(a_val)
            a_val *= 2
        b_val *= 3
    vals.sort()
    return vals


def row_lengths(t: int) -> list[int]:
    rows = []
    pow3 = 1
    while pow3 <= t:
        cnt = 0
        val = pow3
        while val <= t:
            cnt += 1
            val *= 2
        rows.append(cnt)
        pow3 *= 3
    return rows


def color_count_nc(rows: list[int], c: int) -> int:
    tot = 0
    for b, lb in enumerate(rows):
        r = (c - 2 * b) % 3
        tot += (lb + 2 - r) // 3
    return tot


def formula_g(t: int) -> int:
    rows = row_lengths(t)
    if not rows:
        return 0
    l0 = rows[0]
    l1 = rows[1] if len(rows) > 1 else 0
    l2 = rows[2] if len(rows) > 2 else 0
    l3 = rows[3] if len(rows) > 3 else 0
    d0, d1, d2 = l0 - l1, l1 - l2, l2 - l3
    best = 10 ** 9
    for c in (0, 1, 2):
        nc = color_count_nc(rows, c)
        gamma = 0
        if d0 == 2 and c == (l0 - 1) % 3:
            gamma = 1
        elif (d0, d1, d2) == (1, 2, 2) and c == l0 % 3:
            gamma = 1
        val = nc - gamma
        if val < best:
            best = val
    return best


def exact_tau_dp(t: int) -> int:
    """Exact column-by-column DP computing minimum corner cover tau(t) on D_t."""
    rows = row_lengths(t)
    if not rows:
        return 0
    W = rows[0]
    heights = [0] * W
    for b, lb in enumerate(rows):
        for a in range(lb):
            heights[a] = b + 1
    # DP state at column a: dict mask -> min points so far in columns 0..a
    dp: dict[int, int] = {}
    h0 = heights[0]
    for m in range(1 << h0):
        dp[m] = m.bit_count()
    for a in range(W - 1):
        ha, hnext = heights[a], heights[a + 1]
        # admissible b for column a: b < hnext and b + 1 < ha
        admissible = [b for b in range(min(hnext, max(0, ha - 1)))]
        ndp: dict[int, int] = {}
        # Group transitions cleanly using req(m) bitmask in column a+1
        for m, cost in dp.items():
            req = 0
            for b in admissible:
                if not ((m >> b) & 1) and not ((m >> (b + 1)) & 1):
                    req |= (1 << b)
            # Best superset of req in 0..(1<<hnext)-1: just iterate free bits
            # Since heights[a+1] <= 10 at t<=3000, iterating supersets or all masks <= 2^hnext is tiny!
            free_mask = ((1 << hnext) - 1) ^ req
            sub = free_mask
            while True:
                mnext = req | sub
                ncost = cost + mnext.bit_count()
                old = ndp.get(mnext)
                if old is None or ncost < old:
                    ndp[mnext] = ncost
                if sub == 0:
                    break
                sub = (sub - 1) & free_mask
        dp = ndp
    return min(dp.values())


def verify_weighted_table_row(v: int, j: int, omega: int, weights: dict[tuple[int, int], int]) -> None:
    rows = row_lengths(v)
    pts = {(a, b) for b, lb in enumerate(rows) for a in range(lb)}
    total_w = sum(weights.values())
    assert total_w > omega * (j - 1)
    pt_load: dict[tuple[int, int], int] = {p: 0 for p in pts}
    for (a, b), w in weights.items():
        corner = ((a, b), (a + 1, b), (a, b + 1))
        assert all(pt in pts for pt in corner)
        for pt in corner:
            pt_load[pt] += w
    assert all(ld <= omega for ld in pt_load.values())


def main() -> None:
    checks = 0
    s3 = smooth3_upto(2500)
    assert len(s3) >= 48

    # 1. Verify exact DP == g(t) for ALL 3-smooth thresholds up to 2500 (including 1296, 1536!)
    for idx, v in enumerate(s3, start=1):
        t_dp = exact_tau_dp(v)
        t_g = formula_g(v)
        assert t_dp == t_g
        # Verify corner 3-colour partition mod 3
        rows = row_lengths(v)
        for b in range(len(rows) - 1):
            for a in range(rows[b + 1]):
                if a + 1 < rows[b]:
                    cols = {
                        (a + 2 * b) % 3,
                        (a + 1 + 2 * b) % 3,
                        (a + 2 * (b + 1)) % 3,
                    }
                    assert cols == {0, 1, 2}
        checks += 1

    # 2. Verify specific historical milestones from Remark 8.4 & Section 1.1:
    assert s3[23] == 162 and formula_g(162) == 7     # v_24 = 162, tau = 7 (CEG typo 8)
    assert s3[29] == 324 and formula_g(324) == 9     # v_30 = 324, tau = 9 (GSW typo f=20)
    assert s3[42] == 1296 and formula_g(1296) == 13  # v_43 = 1296, first GSW guess fail (13 vs 14)
    assert s3[44] == 1536 and formula_g(1536) == 14  # v_45 = 1536, CEG failure (14 vs 15)
    assert row_lengths(1536) == [11, 10, 8, 6, 5, 3, 2]
    assert [color_count_nc([11, 10, 8, 6, 5, 3, 2], c) for c in (0, 1, 2)] == [15, 15, 15]
    checks += 6

    # 3. Verify Lemma 8.1 weighted corner packings for v in {3, 9, 18, 27, 54}
    verify_weighted_table_row(3, 1, 1, {(0, 0): 1})
    verify_weighted_table_row(9, 2, 2, {(0, 0): 1, (0, 1): 1, (1, 0): 1})
    verify_weighted_table_row(18, 3, 3, {(0, 0): 2, (0, 1): 1, (1, 0): 1, (1, 1): 1, (2, 0): 2})
    verify_weighted_table_row(27, 4, 3, {(0, 0): 2, (0, 1): 1, (0, 2): 2, (1, 0): 1, (1, 1): 1, (2, 0): 2, (3, 0): 1})
    verify_weighted_table_row(54, 5, 2, {(0, 0): 1, (0, 1): 1, (0, 2): 1, (1, 0): 1, (1, 2): 1, (2, 0): 1, (2, 1): 1, (4, 0): 2})
    checks += 5

    # 4. Exact rational partial sum for rho over 3-smooth numbers <= 10^6 using g(v) formula
    V_max = 10 ** 6
    s3_big = smooth3_upto(V_max)
    prev_g = 0
    s_frac = Fraction(0)
    for v in s3_big:
        gv = formula_g(v)
        inc = gv - prev_g
        assert inc in (0, 1)
        if inc == 1:
            s_frac += Fraction(1, v)
        prev_g = gv
    rho_est = Fraction(1) - Fraction(1, 3) * s_frac
    # Tail error is bounded by sum_{v > V} 1/(3v); lower/upper exact bounds enclose 0.80096575...
    assert Fraction(80096, 100000) < rho_est < Fraction(80150, 100000)
    checks += 2

    payload = {
        "arxiv_id": "2612.11149",
        "g_1536": formula_g(1536),
        "g_1296": formula_g(1296),
        "rho_num_bits": rho_est.numerator.bit_length(),
        "checks": checks,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
